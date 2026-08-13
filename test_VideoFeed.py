# Copyright (c) 2018, NVIDIA CORPORATION. All rights reserved.

import unittest
import threading
import numpy as np
import cv2
import thread

from VideoFeed import VideoFeed


class FakeCapture(object):
    def __init__(self, camera_port):
        self.port = camera_port
        self._count = 0

    def read(self):
        self._count += 1
        img = np.full((2, 2, 3), self._count, dtype=np.uint8)
        return True, img


class TestVideoFeed(unittest.TestCase):
    def setUp(self):
        self._orig_capture = cv2.VideoCapture
        cv2.VideoCapture = FakeCapture

        self._orig_start = thread.start_new_thread

        def _start(func, args):
            t = threading.Thread(target=func, args=args)
            t.daemon = True
            t.start()
            return 0

        thread.start_new_thread = _start

    def tearDown(self):
        cv2.VideoCapture = self._orig_capture
        thread.start_new_thread = self._orig_start

    def test_read_returns_copy_and_frame_updates(self):
        feed = VideoFeed(camera_port=0)

        # Initial frame is copied, not shared.
        first = feed.read()
        self.assertIsNotNone(first)
        self.assertTrue(np.array_equal(first, np.full((2, 2, 3), 1, dtype=np.uint8)))
        self.assertIsNot(first, feed.img)

        feed.start()
        for _ in range(100):
            frame = feed.read()
            if frame is not None and not np.array_equal(frame, first):
                break
        else:
            self.fail("frame did not update")

        self.assertIsNot(frame, feed.img)
        feed.stop()
