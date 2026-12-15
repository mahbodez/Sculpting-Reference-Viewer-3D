"""DLSS 5 Neural Rendering through the Neuroframe Engine: its ABI, the engine's
search, and the calls, against a stand-in for the DLL.

The engine itself is not in the repository.  Set ``REFVIEW_NEURAL_ENGINE`` to
a Visual Enhancer folder to run the last test against the real one, on an
RTX 50 series GPU.
"""

from __future__ import annotations

import contextlib
import ctypes
import os
import time

import numpy as np
import pytest

from refview.core.path_trace import NeuralMask, NeuralSettings, NeuralStyle
from refview.trace import neural
from refview.trace.neural import (
    REQUIRED_FILES,
    NeuralBridge,
    NeuralError,
    NeuralPoisonedError,
    NeuralService,
    RenderParameters,
    check_size,
    engine_dir,
    feather,
    render_parameters,
    set_engine_dir,
)


@pytest.fixture(autouse=True)
def _no_engine_folder():
    set_engine_dir(None)
    yield
    set_engine_dir(None)


def _install(folder):
    folder.mkdir(parents=True, exist_ok=True)
    for name in REQUIRED_FILES:
        (folder / name).write_bytes(b"")
    return folder


class _Export:
    """A function as a DLL exports it: callable, and taking ``argtypes`` and ``restype``."""

    def __init__(self, function):
        self.function = function

    def __call__(self, *args):
        return self.function(*args)


class FakeEngine:
    """The engine's exported functions, in Python: inverts the picture, or misbehaves."""

    def __init__(self, abi=11, fail=None, delay=0.0):
        self.abi = abi
        self.fail = fail
        self.delay = delay
        self.params: list[dict] = []
        self.sizes: list[tuple[int, int]] = []
        #: The pictures the engine was given, as ``(h, w, 3)``.
        self.sources: list[np.ndarray] = []
        self.inits = 0
        self.data_dirs: list[str] = []
        self.releases = 0
        for name in dir(self):
            if name.startswith("dlss5nr_"):
                setattr(self, name, _Export(getattr(self, name)))

    def dlss5nr_version(self):
        return b"neuroframe-nr-model-1.4.0-abi11"

    def dlss5nr_gpu_name(self):
        return b"NVIDIA GeForce RTX 5070 Laptop GPU"

    def dlss5nr_frame_abi_version(self):
        return self.abi

    def dlss5nr_init_v2(self, ordinal, directory, data, error, size):
        self.inits += 1
        self.data_dirs.append(data)
        return 1

    def dlss5nr_process_v11(self, source, dest, width, height, params, error, size):
        if self.delay:
            time.sleep(self.delay)
        if self.fail == "raise":
            raise OSError("exception: access violation reading 0x0")
        if self.fail:
            error.value = self.fail.encode()
            return 0
        struct = params._obj
        self.params.append({name: getattr(struct, name) for name, _ in struct._fields_})
        self.sizes.append((width, height))
        count = width * height * 3
        src = np.ctypeslib.as_array(source, shape=(count,))
        self.sources.append(src.reshape(height, width, 3).copy())
        np.ctypeslib.as_array(dest, shape=(count,))[:] = 1.0 - src
        return 1

    def dlss5nr_release_session(self):
        self.releases += 1
        return 1


def test_the_parameters_are_laid_out_as_the_engine_reads_them():
    # The offsets the engine's own parameter check reads (model 1.4.0, ABI 11).
    offsets = {"style": 0x08, "intensity": 0x0C, "tone": 0x10, "structure": 0x14,
               "skin": 0x18, "automask": 0x1C, "reset": 0x20, "nr_passes": 0x24,
               "native_intensity": 0x28, "mask_memory_type": 0x2C, "mask_width": 0x30,
               "mask_height": 0x34, "mask_stride": 0x38, "reserved": 0x3C,
               "mask_plane": 0x40, "mask_revision": 0x48, "motion_mode": 0x50,
               "optical_flow_quality": 0x54}
    for name, offset in offsets.items():
        assert getattr(RenderParameters, name).offset == offset, name
    assert ctypes.sizeof(RenderParameters) == 88


def test_settings_become_the_engines_controls():
    settings = NeuralSettings(style=NeuralStyle.CINEMATIC, intensity=1.5, passes=3,
                              local_tone=0.5, local_structure=0.25, skin_structure=0.75,
                              auto_mask=True)
    params = render_parameters(settings)
    assert params.struct_size == 88 and params.abi_version == 11
    assert params.style == 2
    assert params.intensity == pytest.approx(1.5)
    # The model's own strength stops at one; the rest is the engine's push beyond it.
    assert params.native_intensity == pytest.approx(1.0)
    assert params.tone == pytest.approx(0.5)
    assert params.structure == pytest.approx(0.25)
    assert params.skin == pytest.approx(0.75)
    assert params.nr_passes == 3
    assert params.automask == 1
    # A still: history reset every time, no mask, no motion.
    assert params.reset == 1
    assert params.mask_memory_type == 2 and params.mask_plane == 0 and params.mask_revision == 0
    assert params.motion_mode == 0 and params.optical_flow_quality == 0 and params.reserved == 0
    assert render_parameters(NeuralSettings(intensity=0.4)).native_intensity == pytest.approx(0.4)


def test_values_the_engine_would_refuse_are_kept_in_its_range():
    # One value outside the engine's range fails the whole call, so none is sent.
    params = render_parameters(NeuralSettings(intensity=3.0, passes=9, local_tone=1.5,
                                              local_structure=-0.5, skin_structure=-1.0))
    assert params.intensity == pytest.approx(2.0)
    assert params.nr_passes == 4
    assert params.tone == pytest.approx(1.0)
    assert params.structure == 0.0 and params.skin == 0.0


def test_the_engine_is_found_in_any_of_a_visual_enhancer_folders(tmp_path, monkeypatch):
    monkeypatch.setenv("REFVIEW_RESOURCES", str(tmp_path / "no-resources"))
    assert engine_dir() is None
    root = tmp_path / "Visual Enhancer"
    runtime = _install(root / "bin" / "runtime" / "dlssnr")
    for chosen in (root, root / "bin", root / "bin" / "runtime", runtime):
        set_engine_dir(chosen)
        assert engine_dir() == runtime
    (runtime / REQUIRED_FILES[2]).unlink()
    assert engine_dir() is None
    assert str(root) in neural.missing_reason()


def test_a_bundled_engine_is_used_when_no_folder_is_set(tmp_path, monkeypatch):
    monkeypatch.setenv("REFVIEW_RESOURCES", str(tmp_path))
    bundled = _install(tmp_path / "dlssnr")
    assert engine_dir() == bundled


def test_sizes_outside_the_engines_are_refused():
    check_size(64, 64)
    check_size(7680, 4320)
    for width, height in ((63, 200), (7681, 100), (4400, 4400)):
        with pytest.raises(NeuralError):
            check_size(width, height)


def test_the_bridge_runs_a_picture_through_the_engine(tmp_path):
    engine = FakeEngine()
    bridge = NeuralBridge(tmp_path, library=engine)
    bridge.load()
    assert bridge.version == "neuroframe-nr-model-1.4.0-abi11"
    assert bridge.label == "Neuroframe Engine (model 1.4.0)"
    bridge.initialize()
    bridge.initialize()
    assert engine.inits == 1
    # The engine is given a folder of its own to keep caches in.
    assert engine.data_dirs and engine.data_dirs[0].endswith("neural")
    assert "RTX 5070" in bridge.gpu_name
    rgb = np.random.default_rng(0).random((80, 96, 3), dtype=np.float32)
    out = bridge.process(rgb, NeuralSettings(passes=2))
    np.testing.assert_allclose(out, 1.0 - rgb, atol=1e-6)
    assert engine.sizes == [(96, 80)]
    assert engine.params[0]["nr_passes"] == 2
    # A new size frees the features made for the old one first.
    bridge.process(rgb[:64, :64], NeuralSettings(passes=2))
    assert engine.releases == 1


def test_an_engine_of_another_abi_is_refused(tmp_path):
    bridge = NeuralBridge(tmp_path, library=FakeEngine(abi=5))
    with pytest.raises(NeuralError, match="ABI 5"):
        bridge.load()


def test_an_engine_from_before_abi_11_is_named_by_its_abi(tmp_path):
    """An older engine has none of the new calls: say which ABI, not which call is missing."""
    engine = FakeEngine(abi=6)
    engine.dlss5nr_init_v2 = engine.dlss5nr_process_v11 = None
    bridge = NeuralBridge(tmp_path, library=engine)
    with pytest.raises(NeuralError, match="ABI 6.*needs ABI 11"):
        bridge.load()


def test_an_engine_failure_is_reported_and_the_next_call_still_goes(tmp_path):
    engine = FakeEngine(fail="feature 18 is not supported on this GPU")
    bridge = NeuralBridge(tmp_path, library=engine)
    bridge.load()
    bridge.initialize()
    rgb = np.zeros((64, 64, 3), np.float32)
    with pytest.raises(NeuralError, match="not supported"):
        bridge.process(rgb, NeuralSettings())
    engine.fail = None
    bridge.process(rgb, NeuralSettings())


@pytest.mark.parametrize("fail, delay", [("raise", 0.0), (None, 1.0),
                                         ("device removal detected", 0.0)])
def test_a_crash_or_a_hang_stops_the_engine_for_good(tmp_path, monkeypatch, fail, delay):
    monkeypatch.setattr(neural, "WATCHDOG_SECONDS", 0.2)
    engine = FakeEngine(fail=fail, delay=delay)
    bridge = NeuralBridge(tmp_path, library=engine)
    bridge.load()
    bridge.initialize()
    rgb = np.zeros((64, 64, 3), np.float32)
    with pytest.raises(NeuralPoisonedError):
        bridge.process(rgb, NeuralSettings())
    engine.fail, engine.delay = None, 0.0
    with pytest.raises(NeuralPoisonedError, match="restart"):
        bridge.process(rgb, NeuralSettings())


def test_the_service_says_why_it_cannot_run(tmp_path, monkeypatch):
    monkeypatch.setenv("REFVIEW_RESOURCES", str(tmp_path))
    service = NeuralService()
    try:
        info = service.probe().result(timeout=5)
        assert not info.available
        assert "Preferences" in info.reason
        with pytest.raises(NeuralError):
            service.submit(np.zeros((64, 64, 4), np.float32), NeuralSettings()).result(5)
    finally:
        service.shutdown()


def test_the_service_enhances_and_keeps_the_alpha(tmp_path, monkeypatch):
    monkeypatch.setenv("REFVIEW_RESOURCES", str(tmp_path))
    set_engine_dir(_install(tmp_path / "engine"))
    engine = FakeEngine()
    service = NeuralService(lambda folder: NeuralBridge(folder, library=engine))
    try:
        info = service.probe().result(timeout=5)
        assert info.available and info.engine == "Neuroframe Engine (model 1.4.0)"
        display = np.full((64, 72, 4), 0.25, np.float32)
        display[..., 3] = np.linspace(0.0, 1.0, 72, dtype=np.float32)
        image, info = service.submit(display, NeuralSettings()).result(timeout=5)
        np.testing.assert_allclose(image[..., :3], 0.75, atol=1e-6)
        np.testing.assert_array_equal(image[..., 3], display[..., 3])
        assert "RTX 5070" in info.summary
    finally:
        service.shutdown()


def test_the_mask_is_feathered_at_its_edge():
    coverage = np.zeros((40, 60), np.float32)
    coverage[:, 30:] = 1.0
    np.testing.assert_array_equal(feather(coverage, 0.0), coverage)
    soft = feather(coverage, 3.0)
    row = soft[20]
    # Far from the edge it is as it was; across it, it rises smoothly.
    assert row[:18].max() < 1e-6 and row[42:].min() > 1.0 - 1e-6
    assert 0.3 < row[29] < 0.5 and 0.5 < row[30] < 0.7
    assert np.all(np.diff(row) >= -1e-6)
    assert 0.1 < row[26] < 0.3
    np.testing.assert_allclose(soft, np.broadcast_to(soft[:1], soft.shape), atol=1e-6)
    np.testing.assert_allclose(feather(np.full((8, 8), 0.5), 5.0), 0.5, atol=1e-6)


def _masked_service(tmp_path):
    set_engine_dir(_install(tmp_path / "engine"))
    engine = FakeEngine()
    return engine, NeuralService(lambda folder: NeuralBridge(folder, library=engine))


def _half_covered():
    display = np.full((64, 80, 4), 0.25, np.float32)
    display[..., 3] = 1.0          # the HDRI behind the model: covered, but not a mesh
    coverage = np.zeros((64, 80), np.float32)
    coverage[:, 40:] = 1.0
    return display, coverage


def test_masking_the_output_changes_only_the_meshes(tmp_path, monkeypatch):
    monkeypatch.setenv("REFVIEW_RESOURCES", str(tmp_path))
    engine, service = _masked_service(tmp_path)
    try:
        display, coverage = _half_covered()
        settings = NeuralSettings(mask=NeuralMask.OUTPUT, mask_feather=0.0)
        image, _info = service.submit(display, settings, coverage).result(timeout=5)
        np.testing.assert_allclose(engine.sources[-1], 0.25)   # it saw everything
        np.testing.assert_allclose(image[:, :40, :3], 0.25, atol=1e-6)
        np.testing.assert_allclose(image[:, 40:, :3], 0.75, atol=1e-6)
        np.testing.assert_array_equal(image[..., 3], 1.0)
        # Feathered, the edge blends instead of stepping; far from it nothing moves.
        settings.mask_feather = 4.0
        image, _info = service.submit(display, settings, coverage).result(timeout=5)
        row = image[32, :, 0]
        assert 0.25 < row[39] < row[40] < 0.75
        assert row[:25] == pytest.approx(0.25) and row[55:] == pytest.approx(0.75)
    finally:
        service.shutdown()


def test_masking_the_input_shows_the_engine_only_the_meshes(tmp_path, monkeypatch):
    monkeypatch.setenv("REFVIEW_RESOURCES", str(tmp_path))
    engine, service = _masked_service(tmp_path)
    try:
        display, coverage = _half_covered()
        settings = NeuralSettings(mask=NeuralMask.INPUT, mask_feather=4.0)
        image, _info = service.submit(display, settings, coverage).result(timeout=5)
        seen = engine.sources[-1]
        np.testing.assert_array_equal(seen[:, :40], 0.0)        # the background, black
        np.testing.assert_allclose(seen[:, 40:], 0.25)
        # The black it saw never reaches the picture: the background is as rendered,
        # even where the feathered edge reaches into it.
        np.testing.assert_allclose(image[:, :40, :3], 0.25, atol=1e-6)
        assert image[:, 60:, :3] == pytest.approx(0.75)
    finally:
        service.shutdown()


def test_a_mask_needs_the_mesh_coverage(tmp_path, monkeypatch):
    monkeypatch.setenv("REFVIEW_RESOURCES", str(tmp_path))
    engine, service = _masked_service(tmp_path)
    try:
        display, _coverage = _half_covered()
        with pytest.raises(NeuralError, match="coverage"):
            service.submit(display, NeuralSettings(mask=NeuralMask.OUTPUT)).result(timeout=5)
        assert engine.sources == []
    finally:
        service.shutdown()


def test_the_cuda_context_is_made_one_the_engine_joins():
    """The OptiX denoiser holds the primary context first, with the driver's flags."""
    from refview.trace.neural import share_cuda_context
    from refview.trace.optix.cuda import Cuda, CudaError

    try:
        cuda = Cuda()
    except CudaError as error:
        pytest.skip(str(error))
    flags, active = ctypes.c_uint(), ctypes.c_int()
    share_cuda_context(0)
    cuda._lib.cuDevicePrimaryCtxGetState(cuda.device, ctypes.byref(flags), ctypes.byref(active))
    assert active.value == 1
    assert flags.value & 0x07 == 0x04     # CU_CTX_SCHED_BLOCKING_SYNC


@pytest.mark.skipif(not os.environ.get("REFVIEW_NEURAL_ENGINE"),
                    reason="REFVIEW_NEURAL_ENGINE names no Visual Enhancer folder")
def test_the_real_engine_enhances_a_picture():
    from refview.trace.optix.cuda import Cuda, CudaError

    set_engine_dir(os.environ["REFVIEW_NEURAL_ENGINE"])
    with contextlib.suppress(CudaError):
        # As after an OptiX denoise: the context is already held, with other flags.
        Cuda()
    service = NeuralService()
    try:
        info = service.probe().result(timeout=30)
        assert info.available, info.reason
        y, x = np.mgrid[0:256, 0:320].astype(np.float32)
        display = np.ones((256, 320, 4), np.float32)
        display[..., 0] = x / 320.0
        display[..., 1] = y / 256.0
        display[..., 2] = 0.5 + 0.4 * np.sin(x / 9.0) * np.cos(y / 7.0)
        image, info = service.submit(display, NeuralSettings()).result(timeout=240)
        assert image.shape == display.shape
        assert np.isfinite(image).all()
        assert image.min() >= 0.0 and image.max() <= 1.0
        assert np.abs(image[..., :3] - display[..., :3]).mean() > 1e-3
        print(info.summary)
    finally:
        service.shutdown()


def test_a_relative_engine_folder_is_made_absolute(tmp_path, monkeypatch):
    # Windows refuses a relative DLL directory ("The parameter is incorrect").
    monkeypatch.chdir(tmp_path)
    bridge = NeuralBridge("engine", library=FakeEngine())
    assert bridge.directory == tmp_path / "engine"
    assert bridge.directory.is_absolute()
