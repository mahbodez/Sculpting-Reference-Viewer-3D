"""DLSS Super Resolution for display-referred viewport frames (Windows RTX)."""

import ctypes as ct
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

from ..paths import resources_dir


def jitter(index):
    """Halton (2, 3) offsets in input pixel units for one-sample frames."""
    def radical_inverse(n, base):
        x, weight = 0.0, 1.0
        while n:
            n, digit = divmod(n, base)
            weight /= base
            x += weight * digit
        return x - 0.5

    return radical_inverse(index, 2), radical_inverse(index, 3)


def guides(distance, projection, reprojection, ortho_back=0.0):
    """Project positive view distances to D3D depth and current-to-previous pixels."""
    h, w = distance.shape
    p = projection
    z = np.where(distance > 0, distance - ortho_back, 1)
    ndc = (p[2, 3] - p[2, 2] * z) / (p[3, 3] - p[3, 2] * z)
    ndc = np.where(distance > 0, ndc, 1).clip(-1, 1).astype(np.float32)
    motion = np.zeros((h, w, 2), np.float32)
    if reprojection is not None:
        x = (np.arange(w, dtype=np.float32) + 0.5) * (2 / w) - 1
        y = 1 - (np.arange(h, dtype=np.float32)[:, None] + 0.5) * (2 / h)

        def transform(row):
            a, b, c, d = reprojection[row].astype(np.float32)
            return a * x + b * y + c * ndc + d

        scale = np.maximum(transform(3), 1e-5)
        motion[..., 0] = (transform(0) / scale - x) * (w / 2)
        motion[..., 1] = (transform(1) / scale - y) * (-h / 2)
        motion[distance <= 0] = 0
    return (ndc + 1) * 0.5, motion


def _check(code):
    if code:
        raise RuntimeError(f"NVIDIA NGX/D3D11 error 0x{code:08X}")


class Dlss:
    """One native context. Create, evaluate and release on the same thread."""

    def __init__(self):
        folder = resources_dir() / "dlss"
        if not all((folder / name).is_file() for name in ("refview_dlss.dll", "nvngx_dlss.dll")):
            raise RuntimeError("Missing DLSS runtime in resources/dlss")
        dll = self.dll = ct.CDLL(str(folder / "refview_dlss.dll"))
        ptr = ct.c_void_p
        dll.initialize.argtypes = [ct.POINTER(ptr), ct.c_wchar_p, ct.c_wchar_p]
        dll.initialize.restype = ct.c_uint
        dll.destroy.argtypes = [ptr]
        dll.destroy.restype = None
        dll.upscale.argtypes = [ptr, *([ct.c_uint] * 4), ptr, ptr, ptr, ct.c_int,
                                ct.c_float, ct.c_float, ptr]
        dll.upscale.restype = ct.c_uint
        self.handle = ptr()
        cache = Path(tempfile.gettempdir()) / "refview-ngx"
        cache.mkdir(exist_ok=True)
        code = dll.initialize(ct.byref(self.handle), str(folder), str(cache))
        if code:
            self.close()
            _check(code)
        self.previous = None
        self.history = None

    def close(self):
        if self.handle:
            self.dll.destroy(self.handle)
            self.handle = None

    def process(self, pixels, distance, target, projection, view, history,
                ortho_back=0.0, offset=(0.0, 0.0)):
        h, w, channels = pixels.shape
        tw, th = target
        if channels != 4 or distance.shape != (h, w) or not self.handle:
            raise ValueError("Invalid DLSS frame or context")
        color = np.ascontiguousarray(pixels, dtype=np.uint8)
        current = projection @ view
        reset = self.previous is None or self.history != history
        reprojection = None
        if not reset and not np.array_equal(self.previous, current):
            reprojection = self.previous @ np.linalg.inv(current)
        depth, motion = guides(distance, projection, reprojection, ortho_back)
        depth = np.ascontiguousarray(depth, dtype=np.float32)
        result = np.empty((th, tw, 4), np.uint8)
        _check(self.dll.upscale(self.handle, w, h, tw, th, color.ctypes.data,
                                depth.ctypes.data, motion.ctypes.data, reset,
                                *offset, result.ctypes.data))
        self.previous, self.history = current, history
        # The viewport is composited over its background before reconstruction.
        result[..., 3] = 255
        return result


class DlssWorker:
    def __init__(self):
        self.pool = ThreadPoolExecutor(1, thread_name_prefix="dlss")
        self.engine = None

    def _process(self, *args):
        if self.engine is None:
            self.engine = Dlss()
        return self.engine.process(*args)

    def submit(self, *args):
        return self.pool.submit(self._process, *args)

    def _close(self):
        if self.engine is not None:
            self.engine.close()

    def shutdown(self):
        self.pool.submit(self._close)
        self.pool.shutdown(wait=False)
