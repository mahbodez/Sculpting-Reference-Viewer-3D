"""DLSS projection, fallback and optional native smoke test."""

import numpy as np
import pytest

from refview.core.camera import Camera, Projection
from refview.paths import resources_dir
from refview.trace.dlss import Dlss, DlssWorker, guides, jitter


@pytest.mark.parametrize("projection", list(Projection))
def test_depth_and_camera_motion(projection):
    camera = Camera(projection=projection, near=1.0, far=10.0)
    p = camera.projection_matrix(2.0)
    back = 5.0 if projection is Projection.ORTHOGRAPHIC else 0.0
    distance = np.array([[1 + back, 10 + back, 0, 0]], dtype=np.float32)
    previous = np.eye(4)
    previous[0, 3] = 0.5
    previous[1, 3] = -2
    depth, motion = guides(distance, p, previous, back)
    np.testing.assert_allclose(depth, [[0, 1, 1, 1]], atol=1e-6)
    np.testing.assert_allclose(motion, [[[1, 1], [1, 1], [0, 0], [0, 0]]])
    assert not guides(distance, p, None, back)[1].any()


def test_moving_sample_offsets():
    offsets = {jitter(i) for i in range(1, 129)}
    assert len(offsets) == 128
    assert np.abs(list(offsets)).max() <= 0.5


def test_missing_runtime_is_reported_by_worker(monkeypatch, tmp_path):
    monkeypatch.setenv("REFVIEW_RESOURCES", str(tmp_path))
    worker = DlssWorker()
    try:
        with pytest.raises(RuntimeError, match="Missing DLSS runtime"):
            worker.submit().result(timeout=5)
    finally:
        worker.shutdown()


def test_native_dlss_when_installed():
    if not (resources_dir() / "dlss" / "refview_dlss.dll").is_file():
        pytest.skip("Optional Windows DLSS bridge not installed")
    try:
        engine = Dlss()
    except RuntimeError as error:
        pytest.skip(str(error))
    camera = Camera()
    try:
        for w in (256, 640):
            h = w * 9 // 16
            pixels = np.full((h, w, 4), 120, np.uint8)
            pixels[..., 3] = 255
            distance = np.ones((h, w), np.float32)
            image = engine.process(pixels, distance, (1280, 720),
                                   camera.projection_matrix(16/9), camera.view_matrix(), w)
            assert image.shape == (720, 1280, 4)
            np.testing.assert_allclose(image[360, 640], [120, 120, 120, 255], atol=5)
    finally:
        engine.close()
