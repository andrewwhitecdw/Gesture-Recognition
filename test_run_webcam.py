import ast
from pathlib import Path

SRC = Path(__file__).resolve().parent / "run_webcam.py"


class InitChecker(ast.NodeVisitor):
    def __init__(self):
        self.outside_inits = []
        self.loop_body_resets = []
        self._stack = []

    def visit(self, node):
        self._stack.append(node)
        super().visit(node)
        self._stack.pop()

    def visit_Assign(self, node):
        for target in node.targets:
            if isinstance(target, ast.Name) and target.id == "last_num_humans":
                parent = self._stack[-1] if self._stack else None
                in_loop = any(isinstance(n, ast.While) for n in self._stack)
                if isinstance(parent, ast.While) and node in parent.body:
                    self.loop_body_resets.append(node.lineno)
                elif not in_loop:
                    self.outside_inits.append(node.lineno)
        self.generic_visit(node)


def test_last_num_humans_initialized_once():
    tree = ast.parse(SRC.read_text())
    checker = InitChecker()
    checker.visit(tree)
    assert checker.outside_inits, "last_num_humans should be initialized outside the while loop"
    assert not checker.loop_body_resets, (
        f"last_num_humans should not be reset unconditionally in the while-loop body, "
        f"found at lines {checker.loop_body_resets}"
    )
    print("OK: last_num_humans persists across frames")
