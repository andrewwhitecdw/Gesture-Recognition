import unittest
from DisplayThread import DisplayThread


class TestDisplayThread(unittest.TestCase):
    def test_init_default_rate(self):
        dt = DisplayThread("test")
        self.assertEqual(dt.window_name, "test")
        self.assertEqual(dt.delay, int(1000.0 / 30))
        self.assertTrue(dt.stopped)

    def test_init_custom_rate(self):
        dt = DisplayThread("test", rate=60)
        self.assertEqual(dt.delay, int(1000.0 / 60))


if __name__ == '__main__':
