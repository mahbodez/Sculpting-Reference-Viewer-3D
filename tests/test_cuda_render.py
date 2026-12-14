"""Hardware parity test for both full-image rendering schedules."""

import numpy as np
import pytest

from refview.core.camera import Camera
from refview.core.path_trace import PathTraceSettings, RenderDevice, RenderMethod
from refview.core.settings import RenderSettings, ShadingMode


def test_missing_gpu_dependency_reports_recovery(monkeypatch):
    import sys
    from types import SimpleNamespace

    pytest.importorskip("numba")
    from refview.trace.job import JobState, RenderJob

    monkeypatch.setitem(sys.modules, "refview.trace.gpu", None)
    trace = PathTraceSettings()
    trace.performance.device = RenderDevice.GPU
    scene = SimpleNamespace(params=SimpleNamespace(width=1, height=1))
    job = RenderJob(scene, trace)
    job.run()
    assert job.state is JobState.FAILED
    assert "Select CPU" in job.stats().error


@pytest.mark.parametrize("method", list(RenderMethod))
def test_cuda_matches_cpu(method):
    pytest.importorskip("numba_cuda")
    cuda = pytest.importorskip("numba.cuda")
    if not cuda.is_available():
        pytest.skip("CUDA hardware unavailable")
    from refview.trace.job import JobState, RenderJob
    from refview.trace.scene import PartKind, SceneCache, TraceInputs, TracePart, compile_scene
    from refview.trace.warmup import _tetrahedron

    trace = PathTraceSettings()
    trace.performance.method = method
    trace.performance.bucket_size = 8
    inputs = TraceInputs(
        parts=(TracePart(_tetrahedron(), PartKind.MODEL),),
        camera=Camera(eye=np.array([0., 0., 4.])), width=17, height=13,
        render=RenderSettings(shading_mode=ShadingMode.HUMAN_SKIN), path_trace=trace)
    scene = compile_scene(inputs, SceneCache())
    cpu = RenderJob(scene, trace, samples=4, noise_threshold=0)
    cpu.run()
    assert cpu.state is JobState.DONE, cpu.stats().error
    trace.performance.device = RenderDevice.GPU
    gpu = RenderJob(scene, trace, samples=4, noise_threshold=0)
    gpu.start()
    gpu.wait()
    assert gpu.state is JobState.DONE, gpu.stats().error
    assert gpu.stats().device.startswith("GPU")
    assert gpu.stats().rays == cpu.stats().rays > 0
    for name in ("rgba", "even", "count", "hits", "albedo", "normal", "depth"):
        np.testing.assert_allclose(getattr(gpu.film, name), getattr(cpu.film, name), atol=2e-5)
