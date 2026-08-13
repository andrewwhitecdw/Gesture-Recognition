import threading
import time
import numpy as np
import cv2
import VideoFeed


class FakeCapture(object):
    def __init__(self, port):
        self.port = port

    def read(self):
        return True, np.zeros((4, 4, 3), dtype=np.uint8)


class CountingLock(object):
    def __init__(self):
        self.count = 0
        self._lock = threading.Lock()

    def __enter__(self):
        self._lock.acquire()
        self.count += 1

    def __exit__(self, exc_type, exc_val, exc_tb):
        self._lock.release()


def _make_feed():
    original = cv2.VideoCapture
    cv2.VideoCapture = FakeCapture
    try:
        feed = VideoFeed.VideoFeed(camera_port=0)
        return feed
    finally:
        cv2.VideoCapture = original


def test_read_uses_lock():
    feed = _make_feed()
    lock = CountingLock()
    feed.lock = lock
    feed.read()
    assert lock.count > 0, "read() must acquire self.lock"


def test_frame_update_uses_lock():
    feed = _make_feed()
    lock = CountingLock()
    feed.lock = lock
    feed.stopped = False

    def stop_later():
        time.sleep(0.05)
        feed.stopped = True

    threading.Thread(target=stop_later).start()
    feed.frame_update()
    assert lock.count > 0, "frame_update() must acquire self.lock"


def test_concurrent_read_and_update():
    feed = _make_feed()
    feed.start()
    try:
        for _ in range(50):
            img = feed.read()
            assert isinstance(img, np.ndarray)
            assert img.shape == (4, 4, 3)
            time.sleep(0.001)
    finally:
        feed.stop()
        time.sleep(0.05)
