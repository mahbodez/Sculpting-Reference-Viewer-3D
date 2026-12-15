"""NVIDIA DLSS 5 Neural Rendering on a finished picture, through Merserk's Neuroframe Engine.

DLSS 5 Neural Rendering is an AI model that relights and re-materials a
rendered frame: it gives skin, cloth and stone the lighting response a
photograph has.  NVIDIA offers it to games through its own SDK; the
**Neuroframe Engine** from Merserk's *Visual Enhancer* is what lets it run on
a single still picture.
The engine is not part of this repository.  It is three DLLs --

* ``neuroframe_engine_neural_rendering.dll``, the engine (Merserk),
* ``neuroframe_caller.dll``, its loader shim (Merserk),
* ``nvngx_dlssnr.dll``, NVIDIA's Neural Rendering runtime,

-- found either in the folder the Preferences name (a Visual Enhancer install
or the ``dlssnr`` folder inside one) or bundled with the application in
``resources/dlssnr``.  They need an NVIDIA GeForce RTX 50 series GPU and a
current driver.

What goes in is a *display* picture -- light already developed through the
view transform, exposure and gamma, as the Render window shows it -- in
sRGB values between nought and one, which is what the engine was trained on.
What comes back is the same, relit; the alpha is left as it was.  With a
:class:`~refview.core.path_trace.NeuralMask` the change is kept to the
meshes, by the film's mesh coverage feathered at the edge: either the model
sees the meshes alone on black (the input is masked), or it sees everything
and only the meshes take its change (the output is masked).

The engine shares the CUDA primary context of its GPU and will only start
if that context schedules with blocking sync, as FFmpeg makes it.  The
OptiX denoiser and Open Image Denoise make it first, with the driver's
default, so the flag is set on it just before the engine starts.

The engine keeps NVIDIA's NGX runtime loaded for the life of the process:
its author found that shutting NGX down or unloading it can wedge the
driver, so neither is ever done here.  Every native call runs under a
watchdog, and one that hangs or faults marks the engine unusable until the
application restarts rather than risking a second call into broken state.
"""

from __future__ import annotations

import contextlib
import ctypes
import os
import re
import threading
from concurrent.futures import Future, ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from ..core.path_trace import NeuralMask, NeuralSettings

#: The interface version of the engine's frame calls this module speaks.
BRIDGE_ABI_VERSION = 11
BRIDGE_NAME = "neuroframe_engine_neural_rendering.dll"
SHIM_NAME = "neuroframe_caller.dll"
RUNTIME_NAME = "nvngx_dlssnr.dll"
REQUIRED_FILES = (BRIDGE_NAME, SHIM_NAME, RUNTIME_NAME)

#: The sizes the engine accepts: at least 64 pixels a side, at most 8K.
MIN_SIDE = 64
MAX_LONG_SIDE = 7680
MAX_SHORT_SIDE = 4320

#: How long one pass may take before the engine is taken to have hung.
WATCHDOG_SECONDS = 45.0

_MEMORY_NONE = 2

#: ``CU_CTX_SCHED_BLOCKING_SYNC``, and the scheduling bits it belongs to.
_CU_CTX_SCHED_BLOCKING_SYNC = 0x04
_CU_CTX_SCHED_MASK = 0x07

#: A folder of the artist's to find the engine in; see :func:`set_engine_dir`.
_engine_override: Path | None = None


def set_engine_dir(folder: str | Path | None) -> None:
    """Look for the engine in ``folder`` (from the preferences), or only where it ships."""
    global _engine_override
    if folder is None or not str(folder).strip():
        _engine_override = None
        return
    _engine_override = Path(folder).expanduser()


def _complete(folder: Path) -> bool:
    return all((folder / name).is_file() for name in REQUIRED_FILES)


def engine_dir() -> Path | None:
    """The folder holding all three engine files, or ``None`` when there is none.

    The artist's folder may be a Visual Enhancer install, its ``bin`` or
    ``runtime`` folder, or the ``dlssnr`` folder itself: all are looked in.
    """
    from ..paths import resources_dir

    candidates = []
    if _engine_override is not None:
        root = _engine_override
        candidates += [root, root / "dlssnr", root / "runtime" / "dlssnr",
                       root / "bin" / "runtime" / "dlssnr"]
    candidates.append(resources_dir() / "dlssnr")
    for folder in candidates:
        if _complete(folder):
            return folder
    return None


def data_dir() -> Path:
    """A folder of the user's the engine may keep its caches and logs in."""
    from ..paths import cache_dir

    folder = (cache_dir() / "neural").resolve()
    with contextlib.suppress(OSError):
        folder.mkdir(parents=True, exist_ok=True)
    return folder


def missing_reason() -> str:
    """Why no engine was found, in words that say what to do."""
    if _engine_override is not None:
        return (f"the engine was not found in {_engine_override}; it needs "
                f"{', '.join(REQUIRED_FILES)}")
    return "no engine found; set the Visual Enhancer folder in Preferences > Folders"


def check_size(width: int, height: int) -> None:
    """Raise if the engine cannot take a ``width`` by ``height`` picture."""
    if min(width, height) < MIN_SIDE:
        raise NeuralError(f"{width} x {height} is below the {MIN_SIDE} x {MIN_SIDE} "
                          "Neural Rendering needs")
    if max(width, height) > MAX_LONG_SIDE or min(width, height) > MAX_SHORT_SIDE:
        raise NeuralError(f"{width} x {height} is larger than the {MAX_LONG_SIDE} x "
                          f"{MAX_SHORT_SIDE} Neural Rendering takes")


class NeuralError(RuntimeError):
    """Neural Rendering could not be done, and says why."""


class NeuralPoisonedError(NeuralError):
    """The engine hung or faulted; it is not called again until the application restarts."""


class RenderParameters(ctypes.Structure):
    """The engine's controls for one frame, as its ABI version 11 lays them out.

    Version 11 (Neuroframe model 1.4.0) is not an extension of version 6:
    colour strength, tone preservation, face protection, grain and the
    temporal controls are gone, and the native intensity, mask revision and
    motion controls are new.  The header is not published; the offsets are
    those the engine's own parameter check reads (88 bytes, pinned by the
    tests), and the names are Visual Enhancer's.  The engine refuses tone,
    structure, skin and native intensity outside [0, 1], intensity outside
    [0, 2], and a pass count outside 1 to 4.
    """

    _fields_ = [
        ("struct_size", ctypes.c_uint32),
        ("abi_version", ctypes.c_uint32),
        ("style", ctypes.c_int32),
        ("intensity", ctypes.c_float),
        ("tone", ctypes.c_float),
        ("structure", ctypes.c_float),
        ("skin", ctypes.c_float),
        ("automask", ctypes.c_int32),
        ("reset", ctypes.c_int32),
        ("nr_passes", ctypes.c_int32),
        ("native_intensity", ctypes.c_float),
        ("mask_memory_type", ctypes.c_uint32),
        ("mask_width", ctypes.c_uint32),
        ("mask_height", ctypes.c_uint32),
        ("mask_stride", ctypes.c_uint32),
        #: A switch (nought or one) the engine checks but a still never sets.
        ("reserved", ctypes.c_uint32),
        ("mask_plane", ctypes.c_uint64),
        ("mask_revision", ctypes.c_uint64),
        #: Nought for a still; video uses the GPU's optical flow.
        ("motion_mode", ctypes.c_uint32),
        ("optical_flow_quality", ctypes.c_uint32),
    ]


def render_parameters(settings: NeuralSettings) -> RenderParameters:
    """The engine's controls for a still picture with ``settings``.

    A still has no frame before it, so every evaluation starts the engine's
    history afresh (``reset``) and motion is off.  The model's own strength
    (``native_intensity``) is the intensity up to one, as Visual Enhancer
    sets it; beyond one the engine pushes the result further on its own.
    Values are clamped to what the engine accepts, since one outside its
    range fails the whole call.
    """

    def unit(value: float) -> float:
        return min(1.0, max(0.0, float(value)))

    value = RenderParameters()
    value.struct_size = ctypes.sizeof(RenderParameters)
    value.abi_version = BRIDGE_ABI_VERSION
    value.style = settings.style.code
    value.intensity = min(2.0, max(0.0, float(settings.intensity)))
    value.tone = unit(settings.local_tone)
    value.structure = unit(settings.local_structure)
    value.skin = unit(settings.skin_structure)
    value.automask = int(bool(settings.auto_mask))
    value.reset = 1
    value.nr_passes = min(4, max(1, int(settings.passes)))
    value.native_intensity = min(1.0, value.intensity)
    value.mask_memory_type = _MEMORY_NONE
    value.motion_mode = 0
    value.optical_flow_quality = 0
    return value


def share_cuda_context(ordinal: int = 0) -> None:
    """Make the CUDA primary context of device ``ordinal`` one the engine accepts.

    The engine joins the primary context and refuses one that does not
    schedule with blocking sync.  The driver lets the flag be changed while
    the context is in use; the denoisers sharing it only wait differently.
    Nothing is done without an NVIDIA driver: the engine then says why.
    """
    try:
        cuda = ctypes.WinDLL("nvcuda.dll")
    except (AttributeError, OSError):
        return
    if cuda.cuInit(0) != 0:
        return
    device = ctypes.c_int()
    if cuda.cuDeviceGet(ctypes.byref(device), int(ordinal)) != 0:
        return
    flags = ctypes.c_uint()
    active = ctypes.c_int()
    if cuda.cuDevicePrimaryCtxGetState(device, ctypes.byref(flags), ctypes.byref(active)) != 0:
        return
    if flags.value & _CU_CTX_SCHED_MASK == _CU_CTX_SCHED_BLOCKING_SYNC:
        return
    wanted = (flags.value & ~_CU_CTX_SCHED_MASK) | _CU_CTX_SCHED_BLOCKING_SYNC
    set_flags = getattr(cuda, "cuDevicePrimaryCtxSetFlags_v2", None) \
        or cuda.cuDevicePrimaryCtxSetFlags
    set_flags(device, ctypes.c_uint(wanted))


def _box_blur(values: np.ndarray, radius: int, axis: int) -> np.ndarray:
    """The mean over ``2 * radius + 1`` pixels along ``axis``, the edge repeated."""
    pad = [(0, 0)] * values.ndim
    pad[axis] = (radius + 1, radius)
    sums = np.cumsum(np.pad(values, pad, mode="edge"), axis=axis, dtype=np.float64)
    n = values.shape[axis]
    upper = np.take(sums, np.arange(2 * radius + 1, 2 * radius + 1 + n), axis=axis)
    lower = np.take(sums, np.arange(0, n), axis=axis)
    return ((upper - lower) / (2 * radius + 1)).astype(np.float32)


def feather(coverage: np.ndarray, radius: float) -> np.ndarray:
    """``coverage`` softened by about ``radius`` pixels, so its edge does not alias.

    Three box blurs of the same width, each way, come close to a Gaussian of
    standard deviation ``radius``.
    """
    mask = np.clip(np.asarray(coverage, np.float32), 0.0, 1.0)
    box = int(round((np.sqrt(1.0 + 4.0 * float(radius) ** 2) - 1.0) / 2.0))
    if box <= 0:
        return mask
    for _ in range(3):
        mask = _box_blur(_box_blur(mask, box, 0), box, 1)
    return np.clip(mask, 0.0, 1.0)


def masked(rgb: np.ndarray, coverage: np.ndarray | None,
           settings: NeuralSettings) -> tuple[np.ndarray, np.ndarray | None]:
    """What the engine is given for ``rgb``, and the weight its change is kept with.

    The weight is ``None`` when the whole picture is enhanced.  Masking the
    output, the feathered edge reaches both ways across the outline.  Masking
    the input, it stays inside it: beyond the outline the model saw only
    black, and what it made of that is no change to keep.
    """
    if settings.mask is NeuralMask.OFF:
        return rgb, None
    if coverage is None or coverage.shape != rgb.shape[:2]:
        raise NeuralError("masking to the meshes needs the render's mesh coverage")
    coverage = np.clip(coverage, 0.0, 1.0)
    weight = feather(coverage, settings.mask_feather)
    if settings.mask is NeuralMask.INPUT:
        return rgb * coverage[..., None], weight * coverage
    return rgb, weight


def composite(rgb: np.ndarray, given: np.ndarray, enhanced: np.ndarray,
              weight: np.ndarray | None) -> np.ndarray:
    """``rgb`` with the engine's change (``enhanced`` over ``given``) kept by ``weight``.

    The change, not the enhanced picture, is laid on: where the input was
    masked, the meshes' edge pixels (part mesh, part black going in) take
    only what the model did to them, not the black.
    """
    if weight is None:
        return enhanced
    return np.clip(rgb + weight[..., None] * (enhanced - given), 0.0, 1.0)


def _text(value: bytes | None) -> str:
    return value.decode("utf-8", "replace") if value else ""


_c_float_p = ctypes.POINTER(ctypes.c_float)
#: The engine calls this module uses: name, argument types, result type.
_SIGNATURES = {
    "dlss5nr_version": ([], ctypes.c_char_p),
    "dlss5nr_gpu_name": ([], ctypes.c_char_p),
    "dlss5nr_frame_abi_version": ([], ctypes.c_uint32),
    # ordinal, runtime folder (NVIDIA's DLL), data folder (the engine's caches).
    "dlss5nr_init_v2": ([ctypes.c_int, ctypes.c_wchar_p, ctypes.c_wchar_p, ctypes.c_char_p,
                         ctypes.c_int], ctypes.c_int),
    "dlss5nr_process_v11": ([_c_float_p, _c_float_p, ctypes.c_int, ctypes.c_int,
                             ctypes.POINTER(RenderParameters), ctypes.c_char_p, ctypes.c_int],
                            ctypes.c_int),
}


class NeuralBridge:
    """The engine, loaded once, and the calls into it.

    ``library`` stands in for the DLL in tests: anything with the engine's
    functions as attributes.
    """

    def __init__(self, directory: Path, library=None) -> None:
        # Absolute: Windows refuses a relative DLL directory, and the engine
        # is handed this path to find NVIDIA's runtime by.
        self.directory = Path(directory).resolve()
        self._library = library
        #: A stand-in has no GPU of its own to prepare.
        self._native = library is None
        self._dll_directory = None
        self.version = "unloaded"
        self.gpu_name = ""
        self._initialized = False
        self._poisoned = ""
        self._kept: list = []
        self._feature_shape: tuple | None = None

    @property
    def label(self) -> str:
        """"Neuroframe Engine (model 1.4.0)", from what the engine calls itself."""
        match = re.fullmatch(r"neuroframe-nr-model-([\w.]+?)(?:-abi\d+)?", self.version)
        return f"Neuroframe Engine (model {match.group(1)})" if match \
            else f"Neuroframe Engine {self.version}"

    @property
    def poisoned(self) -> str:
        return self._poisoned

    def load(self) -> None:
        """Load the engine and check it speaks this module's ABI; binds no GPU yet."""
        if self._library is None:
            if not _complete(self.directory):
                raise NeuralError(missing_reason())
            loader = getattr(ctypes, "WinDLL", None)
            if loader is None:
                raise NeuralError("Neural Rendering runs on Windows only")
            if hasattr(os, "add_dll_directory"):
                # The engine's own dependencies sit beside it.
                self._dll_directory = os.add_dll_directory(str(self.directory))
            try:
                self._library = loader(str(self.directory / BRIDGE_NAME))
            except OSError as error:
                raise NeuralError(f"the engine could not be loaded: {error}") from error
        library = self._library
        for name in ("dlss5nr_version", "dlss5nr_frame_abi_version"):
            function = getattr(library, name, None)
            if function is None:
                raise NeuralError(f"the engine has no {name}; it is not a Neuroframe Engine")
            function.argtypes, function.restype = _SIGNATURES[name]
        self.version = _text(library.dlss5nr_version()) or "unknown"
        abi = int(library.dlss5nr_frame_abi_version())
        if abi != BRIDGE_ABI_VERSION:
            raise NeuralError(f"Neuroframe Engine {self.version} speaks ABI {abi}; this "
                              f"version of refview needs ABI {BRIDGE_ABI_VERSION}")
        self._bind(library)

    @staticmethod
    def _bind(library) -> None:
        """Give the engine's calls their C types, refusing an engine that lacks one."""
        for name, (argtypes, restype) in _SIGNATURES.items():
            function = getattr(library, name, None)
            if function is None:
                raise NeuralError(f"the engine has no {name}; it may be too old or too new")
            function.argtypes = argtypes
            function.restype = restype
        release = getattr(library, "dlss5nr_release_session", None)
        if release is not None:
            release.argtypes = []
            release.restype = ctypes.c_int

    def _guard(self) -> None:
        if self._poisoned:
            raise NeuralPoisonedError(
                f"Neural Rendering stopped after {self._poisoned}; restart refview to use it again")

    def _call(self, label: str, function, keep: tuple = (), timeout: float = WATCHDOG_SECONDS):
        """Run a native call on a thread of its own, and give up on it if it hangs."""
        done = threading.Event()
        outcome: list = []
        failure: list = []

        def invoke() -> None:
            try:
                outcome.append(function())
            except BaseException as error:  # noqa: BLE001 -- reported below
                failure.append(error)
            finally:
                done.set()

        threading.Thread(target=invoke, name=f"neural-{label}", daemon=True).start()
        if not done.wait(timeout):
            self._poisoned = f"{label} took longer than {timeout:g} seconds"
            # Native code may still be writing into these; keep them alive.
            self._kept.extend(keep)
            self._guard()
        if failure:
            self._poisoned = f"a native error during {label} ({failure[0]})"
            self._guard()
        return outcome[0]

    def initialize(self, ordinal: int = 0) -> None:
        """Bind the engine to the CUDA device ``ordinal``; done once per process."""
        self._guard()
        if self._initialized:
            return
        if self._native:
            share_cuda_context(ordinal)
        error = ctypes.create_string_buffer(4096)
        data = data_dir()
        ok = self._call("start-up", lambda: self._library.dlss5nr_init_v2(
            int(ordinal), str(self.directory), str(data), error, len(error)), (error,))
        if not ok:
            raise NeuralError(f"the engine could not start: "
                              f"{_text(error.value) or 'no reason given'}")
        self._initialized = True
        self.gpu_name = _text(self._library.dlss5nr_gpu_name()) or "NVIDIA GPU"

    def process(self, rgb: np.ndarray, settings: NeuralSettings) -> np.ndarray:
        """Neural Rendering of ``rgb``, an ``(h, w, 3)`` display picture in [0, 1]."""
        self._guard()
        h, w = rgb.shape[:2]
        check_size(w, h)
        source = np.ascontiguousarray(np.clip(rgb[..., :3], 0.0, 1.0), dtype=np.float32)
        out = np.empty_like(source)
        params = render_parameters(settings)
        shape = (w, h, params.nr_passes)
        if self._feature_shape is not None and self._feature_shape != shape:
            # The engine's features are made for one size; free them for the next.
            self.release()
        error = ctypes.create_string_buffer(4096)
        ok = self._call(
            "Neural Rendering",
            lambda: self._library.dlss5nr_process_v11(
                source.ctypes.data_as(_c_float_p), out.ctypes.data_as(_c_float_p), w, h,
                ctypes.byref(params), error, len(error)),
            (source, out, params, error),
            timeout=min(180.0, WATCHDOG_SECONDS * params.nr_passes),
        )
        if not ok:
            detail = _text(error.value) or "no reason given"
            if any(word in detail.lower() for word in (
                    "corrupt", "access violation", "device removal", "device recovery",
                    "reinitialization failed")):
                self._poisoned = detail
                self._guard()
            raise NeuralError(detail)
        self._feature_shape = shape
        return np.clip(out, 0.0, 1.0)

    def release(self) -> None:
        """Free the engine's features, keeping NGX itself loaded (never shut down)."""
        self._feature_shape = None
        release = getattr(self._library, "dlss5nr_release_session", None)
        if release is not None and self._initialized and not self._poisoned:
            self._call("release", release)


@dataclass(frozen=True)
class NeuralInfo:
    """Whether Neural Rendering can run here, and on what."""

    available: bool
    #: "Neuroframe Engine (model 1.4.0)", once the engine is loaded.
    engine: str = ""
    #: The GPU it runs on, once it has run.
    device: str = ""
    reason: str | None = None

    @property
    def summary(self) -> str:
        if not self.available:
            return f"DLSS 5 Neural Rendering: {self.reason}"
        where = f" on {self.device}" if self.device else ""
        return f"DLSS 5 Neural Rendering ({self.engine}){where}"


class NeuralService:
    """The one thread Neural Rendering runs on, and the engine it has loaded.

    One thread, so NGX is always called from where it was started and two
    pictures are never enhanced at once.  The engine can be loaded only once
    in a process: if the preferences point at another folder later, the
    change takes effect at the next start.
    """

    def __init__(self, bridge_factory=NeuralBridge) -> None:
        self._pool = ThreadPoolExecutor(1, thread_name_prefix="neural")
        self._factory = bridge_factory
        self._bridge: NeuralBridge | None = None
        self._error: str | None = None
        self._info: NeuralInfo | None = None
        self._lock = threading.Lock()

    def probe(self) -> Future:
        """Find out, on the service thread, whether the engine is here.

        The future holds a :class:`NeuralInfo`.
        """
        return self._pool.submit(self._probe)

    def info(self) -> NeuralInfo | None:
        """What the last probe found, or ``None`` before one has finished."""
        with self._lock:
            return self._info

    def _set_info(self, info: NeuralInfo) -> NeuralInfo:
        with self._lock:
            self._info = info
        return info

    def _probe(self) -> NeuralInfo:
        directory = engine_dir()
        if self._bridge is not None:
            if directory is not None and directory.resolve() != self._bridge.directory:
                return self._set_info(NeuralInfo(
                    False, reason="restart refview to use the engine in the new folder"))
            if self._bridge.poisoned:
                return self._set_info(NeuralInfo(False, reason=self._bridge.poisoned))
            return self._set_info(NeuralInfo(True, self._bridge.label,
                                             self._bridge.gpu_name))
        if directory is None:
            return self._set_info(NeuralInfo(False, reason=missing_reason()))
        bridge = self._factory(directory)
        try:
            bridge.load()
        except Exception as error:  # noqa: BLE001 -- shown in the panel
            return self._set_info(NeuralInfo(False, reason=str(error)))
        self._bridge = bridge
        return self._set_info(NeuralInfo(True, bridge.label))

    def submit(self, display: np.ndarray, settings: NeuralSettings,
               coverage: np.ndarray | None = None) -> Future:
        """Enhance ``display``, ``(h, w, 4)`` display values, off the calling thread.

        ``coverage``, ``(h, w)``, is how much of each pixel the meshes cover
        (:meth:`~refview.trace.film.Film.mesh_pass`); the settings' mask
        needs it.  The future holds ``(image, info)``: the enhanced
        ``(h, w, 4)`` picture with the alpha it came with, and where it was done.
        """
        return self._pool.submit(self._enhance, display, settings, coverage)

    def _enhance(self, display: np.ndarray, settings: NeuralSettings,
                 coverage: np.ndarray | None = None):
        info = self._probe()
        if not info.available or self._bridge is None:
            raise NeuralError(info.reason or "Neural Rendering is not available")
        rgb = np.clip(display[..., :3], 0.0, 1.0)
        given, weight = masked(rgb, coverage, settings)
        bridge = self._bridge
        bridge.initialize()
        enhanced = bridge.process(given, settings)
        out = np.empty(display.shape, np.float32)
        out[..., :3] = composite(rgb, given, enhanced, weight)
        out[..., 3] = display[..., 3] if display.shape[-1] > 3 else 1.0
        info = self._set_info(NeuralInfo(True, bridge.label,
                                         bridge.gpu_name))
        return out, info

    def shutdown(self) -> None:
        def close():
            if self._bridge is not None:
                with contextlib.suppress(Exception):
                    self._bridge.release()

        with contextlib.suppress(Exception):
            self._pool.submit(close).result(timeout=5.0)
        self._pool.shutdown(wait=False, cancel_futures=True)
