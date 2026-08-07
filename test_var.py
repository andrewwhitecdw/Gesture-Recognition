import unittest
import sys

sys.path.insert(0, '.')

from Var import Var


class TestVar(unittest.TestCase):
    def test_default_num_features(self):
        v = Var()
        self.assertEqual(v.features, ['xDist', 'yDist', 'ScoreAvgs'])
        self.assertEqual(v.num_features, 3)


if __name__ == '__main__':
