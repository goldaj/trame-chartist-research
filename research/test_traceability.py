"""Provenance fixtures: synthetic tensors and temporary local Git only."""
import copy
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest

import torch

from research.traceability import is_sha256, model_state_sha256, source_code_commit


class TraceabilityTests(unittest.TestCase):
    def test_hash_covers_parameters_and_persistent_buffers(self):
        model = torch.nn.Linear(2, 1, dtype=torch.float64)
        model.register_buffer("marker", torch.tensor(1.0))
        duplicate = copy.deepcopy(model)
        original = model_state_sha256(model)
        self.assertTrue(is_sha256(original))
        self.assertEqual(original, model_state_sha256(duplicate))
        with torch.no_grad():
            duplicate.weight.add_(1)
        self.assertNotEqual(original, model_state_sha256(duplicate))
        duplicate = copy.deepcopy(model)
        duplicate.marker.add_(1)
        self.assertNotEqual(original, model_state_sha256(duplicate))
        self.assertFalse(is_sha256("z" * 64))

    def test_real_checkout_must_be_clean(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertEqual(source_code_commit(root, require_clean=False),
                             "unavailable_fixture_only")
            with self.assertRaises(RuntimeError):
                source_code_commit(root, require_clean=True)
            def git(*args):
                subprocess.run(["git", "-C", tmp, *args], check=True,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            git("init")
            git("config", "user.name", "TRAME fixture")
            git("config", "user.email", "fixture@example.invalid")
            (root / "model.py").write_text("x=1\n")
            git("add", "model.py")
            git("commit", "-m", "fixture")
            sha = source_code_commit(root, require_clean=True)
            self.assertEqual(len(sha), 40)
            (root / "model.py").write_text("x=2\n")
            with self.assertRaises(RuntimeError):
                source_code_commit(root, require_clean=True)
            git("checkout", "--", "model.py")
            (root / "untracked.py").write_text("y=1\n")
            with self.assertRaises(RuntimeError):
                source_code_commit(root, require_clean=True)
            self.assertEqual(source_code_commit(root, require_clean=False), sha)


if __name__ == "__main__":
    unittest.main()
