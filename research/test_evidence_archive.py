"""Artificial local files only; no real results or market data."""
import copy
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from research.evidence_archive import verify_files


class EvidenceArchiveTests(unittest.TestCase):
    def test_hash_and_size(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            payload = b"synthetic fixture"
            path = root / "report.json"
            path.write_bytes(payload)
            row = {"path": "report.json", "bytes": len(payload),
                   "sha256": hashlib.sha256(payload).hexdigest()}
            manifest = {"schema_version": 1, "files": [row]}
            self.assertEqual(verify_files(manifest, root), [row])
            path.write_bytes(b"x" * len(payload))
            with self.assertRaises(ValueError):
                verify_files(manifest, root)
            path.unlink()
            with self.assertRaises(ValueError):
                verify_files(manifest, root)

    def test_invalid_paths_duplicates_and_symlinks(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "r").write_bytes(b"x")
            row = {"path": "r", "bytes": 1,
                   "sha256": hashlib.sha256(b"x").hexdigest()}
            manifest = {"schema_version": 1, "files": [row]}
            for name in ("../r", "/r", "r/../r", "a//r", "C:/r", "a\\r"):
                changed = copy.deepcopy(manifest)
                changed["files"][0]["path"] = name
                with self.assertRaises(ValueError):
                    verify_files(changed, root)
            with self.assertRaises(ValueError):
                verify_files({"schema_version": 1, "files": [row, row]}, root)
            with self.assertRaises(ValueError):
                verify_files({"schema_version": 1, "files": []}, root)
            try:
                (root / "link").symlink_to(root / "r")
            except (OSError, NotImplementedError):
                self.skipTest("symlinks unavailable")
            with self.assertRaises(ValueError):
                verify_files({"schema_version": 1,
                              "files": [{**row, "path": "link"}]}, root)


if __name__ == "__main__":
    unittest.main()
