import os
import shutil
import subprocess
import sys
import tempfile
import unittest

REPO_DIR = os.path.dirname(os.path.abspath(__file__))
RENAMER = os.path.join(REPO_DIR, "renamer.py")


class TestRenamer(unittest.TestCase):
    def test_buffer_parsed_as_int(self):
        with tempfile.TemporaryDirectory() as tmp:
            videos = os.path.join(tmp, "data", "video", "videos")
            labels = os.path.join(tmp, "data", "video", "labels")
            os.makedirs(videos)
            os.makedirs(labels)
            open(os.path.join(videos, "1.npz"), "w").close()
            open(os.path.join(labels, "1.txt"), "w").close()

            subprocess.run(
                [sys.executable, RENAMER, "--buffer", "10"],
                cwd=tmp,
                check=True,
            )

            self.assertTrue(os.path.exists(os.path.join(videos, "11.npz")))
            self.assertTrue(os.path.exists(os.path.join(labels, "11.txt")))
