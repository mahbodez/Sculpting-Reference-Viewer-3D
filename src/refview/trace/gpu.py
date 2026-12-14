"""CUDA path tracing with the same integrator and film sums as the CPU.

Keep the scene resident. Stage only one tile of film at a time so a large
output need not fit in VRAM. Publish sums after the device finishes the tile.
"""

import warnings

import numpy as np
from numba import cuda
from numba.cuda.core.errors import NumbaPerformanceWarning

from .film import Film
from .geometry import STACK_SIZE
from .integrator import accumulate


@cuda.jit(cache=True)
def _trace(geo, shading, params, rgba, even, count, hits, albedo, normal, depth,
           converged, rays, x0, y0, s0, s1):
    x, y = cuda.grid(2)
    if y >= count.shape[0] or x >= count.shape[1] or converged[y, x]:
        return
    stack = cuda.local.array(STACK_SIZE, np.int32)
    stack_t = cuda.local.array(STACK_SIZE, np.float64)
    rays[y, x] = accumulate(geo, shading, params, rgba, even, count, hits, albedo,
                            normal, depth, x, y, x + x0, y + y0, s0, s1, stack, stack_t)


def _upload(record, previous=None, resident=None):
    def upload(i, a):
        if not isinstance(a, np.ndarray):
            return a
        if previous is not None and previous[i] is a:
            return resident[i]
        return cuda.to_device(np.ascontiguousarray(a))

    return type(record)(*(upload(i, a) for i, a in enumerate(record)))


class CudaRenderer:
    def __init__(self, scene):
        if not cuda.is_available():
            raise RuntimeError("No compatible CUDA device found.")
        name = cuda.get_current_device().name
        self.name = f"GPU ({name.decode() if isinstance(name, bytes) else name})"
        self.host = (scene.geometry, scene.shading, scene.params)
        self.scene = tuple(map(_upload, self.host))
        # Compile before the sampling time limit starts.
        self.render(Film(1, 1), (0, 0, 1, 1), 0, 0)

    def update(self, scene):
        """Reuse the scene cache's unchanged mesh and environment on camera moves."""
        host = (scene.geometry, scene.shading, scene.params)
        self.scene = tuple(map(_upload, host, self.host, self.scene))
        self.host = host

    def render(self, film, rect, s0, s1):
        x0, y0, x1, y1 = rect
        w, h = x1 - x0, y1 - y0
        tile = Film(w, h, film.passes)
        names = ("rgba", "even", "count", "hits", "albedo", "normal", "depth")
        arrays = [getattr(tile, name) for name in names]
        region = np.s_[y0:y1, x0:x1]
        mask = np.ascontiguousarray(film.converged[region])
        rays = np.zeros((h, w), np.int64)
        buffers = [cuda.to_device(array) for array in (*arrays, mask, rays)]
        with warnings.catch_warnings():
            # Small buckets and partial edge tiles intentionally use a small grid.
            warnings.filterwarnings("ignore", ".*Grid size", NumbaPerformanceWarning)
            _trace[((w + 7) // 8, (h + 7) // 8), (8, 8)](
                *self.scene, *buffers, x0, y0, s0, s1)
        for buffer, array in zip(buffers, (*arrays, mask, rays), strict=True):
            if array.size and array is not mask:
                buffer.copy_to_host(array)
        for name in names:
            getattr(film, name)[region] += getattr(tile, name)
        return int(tile.count.sum()), int(rays.sum())
