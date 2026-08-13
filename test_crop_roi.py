import sys
from unittest.mock import MagicMock, patch

# The estimator module imports a compiled pafprocess extension; provide a stub.
sys.modules['tf_pose.pafprocess'] = MagicMock()
sys.modules['tf_pose.pafprocess.pafprocess'] = MagicMock()

import numpy as np
import pytest

from tf_pose.estimator import TfPoseEstimator


@pytest.fixture
def estimator():
    with patch.object(TfPoseEstimator, '__init__', lambda self, *args, **kwargs: None):
        est = TfPoseEstimator.__new__(TfPoseEstimator)
        est.target_size = (320, 240)
        yield est


def test_crop_roi_returns_padded_image_when_crop_smaller_than_target(estimator):
    """When the requested ROI extends past the image border, _crop_roi must
    return a target-sized canvas with the available pixels centered and the
    missing area padded with zeros."""
    img = np.ones((100, 100, 3), dtype=np.uint8) * 255

    result = estimator._crop_roi(img, 0.0, 0.0)

    assert result is not None
    assert result.shape == (240, 320, 3)
    # Centered copy region contains the original image.
    assert np.all(result[70:170, 110:210] == 255)
