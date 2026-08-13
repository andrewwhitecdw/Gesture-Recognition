import unittest
import numpy as np

try:
    import DataLoader
    from DataLoader import DataLoader as DataLoaderClass
    IMPORT_OK = True
except Exception as e:
    IMPORT_OK = str(e)


class TestDataLoader(unittest.TestCase):
    def setUp(self):
        if IMPORT_OK is not True:
            raise unittest.SkipTest("DataLoader import failed: %s" % IMPORT_OK)

    def _make_instance(self):
        d = DataLoaderClass.__new__(DataLoaderClass)
        d.num_classes = 2
        d.classes = {0: "class_a", 1: "class_b"}
        d.num_features = 1
        d.num_joints = 3
        d.m_score = False
        d.debug = False
        return d

    def test_label_file_is_closed_after_reading(self):
        class FakeFile(object):
            def __init__(self, content):
                self.content = content
                self.closed = False
            def read(self):
                return self.content
            def __enter__(self):
                return self
            def __exit__(self, *exc):
                self.closed = True
                return False

        created = []
        def fake_open(path, mode):
            f = FakeFile("class_a")
            created.append(f)
            return f

        original_open = getattr(DataLoader, "open", open)
        DataLoader.open = fake_open
        try:
            d = self._make_instance()
            fn = {
                "data": {"item": lambda: {0: np.zeros((1, 3))}},
                "isBadData": np.array([False]),
            }
            d.npz_to_npy(fn, "/fake/label.txt")
        finally:
            DataLoader.open = original_open

        self.assertEqual(len(created), 1)
        self.assertTrue(created[0].closed)


if __name__ == "__main__":
