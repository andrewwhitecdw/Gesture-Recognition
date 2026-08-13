import ast
import unittest


class TestMScoreAssignment(unittest.TestCase):
    def test_m_score_uses_args(self):
        with open("popnn_torch.py") as f:
            tree = ast.parse(f.read())

        m_score_assigns = [
            node for node in ast.walk(tree)
            if isinstance(node, ast.Assign)
            and any(
                isinstance(t, ast.Name) and t.id == "m_score"
                for t in node.targets
            )
        ]
        self.assertEqual(len(m_score_assigns), 1)
        value = m_score_assigns[0].value
        self.assertIsInstance(value, ast.Attribute)
        self.assertEqual(value.attr, "m_score")
        self.assertIsInstance(value.value, ast.Name)
        self.assertEqual(value.value.id, "args")

