import sys
import unittest

# Provide lightweight stubs for the heavy imports used by DisplayThread.py so
# unit tests can run without requiring cv2/numpy/thread to be installed.
for _mod in ('cv2', 'numpy', 'thread'):
    sys.modules[_mod] = type(sys)('mock_' + _mod)

from DisplayThread import DisplayThread


class DisplayThreadTests(unittest.TestCase):

    def test_delay_uses_supplied_rate(self):
        dt = DisplayThread('window', rate=25)
        self.assertEqual(dt.delay, 40)

    def test_default_rate_is_30(self):
        dt = DisplayThread('window')
        self.assertEqual(dt.delay, 33)

    def test_signature_is_backward_compatible(self):
        # The original single-argument call must still work and no longer
        # raises NameError from the undefined variable `v`.
        dt = DisplayThread('window')
        self.assertEqual(dt.window_name, 'window')
        self.assertTrue(dt.stopped)
        self.assertIsNone(dt.thread_handle)


if __name__ == '__main__':
