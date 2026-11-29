"""Check explicitly listed experiment evidence files in a local authorized copy.

This is a storage-integrity check, not a financial/data-provenance audit.
It does not download, discover, publish or recreate evidence.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re


def verify_files(manifest: dict, root: Path) -> list[dict]:
    """Fail closed on missing, unsafe, duplicated or changed evidence files."""
    if not isinstance(manifest, dict) or manifest.get("schema_version") != 1:
        raise ValueError("unsupported evidence manifest schema")
    root = Path(root).resolve(strict=True)
    if not root.is_dir():
        raise ValueError("evidence root must be a directory")
    records = manifest.get("files")
    if not isinstance(records, list) or not records:
        raise ValueError("no evidence files listed")
    seen = set()
    verified = []
    for record in records:
        if not isinstance(record, dict):
            raise ValueError("invalid evidence record")
        name, size, expected = (record.get(k) for k in ("path", "bytes", "sha256"))
        if not isinstance(name, str) or not name or "\\" in name:
            raise ValueError("evidence paths must be relative POSIX paths")
        relative = PurePosixPath(name)
        if (relative.is_absolute() or ":" in name or name != relative.as_posix()
                or not relative.parts or ".." in relative.parts or relative == PurePosixPath(".")):
            raise ValueError("unsafe evidence path")
        if name in seen:
            raise ValueError("duplicate evidence path")
        seen.add(name)
        if type(size) is not int or size < 0 or not isinstance(expected, str) or not re.fullmatch(r"[0-9a-f]{64}", expected):
            raise ValueError(f"invalid size or SHA-256: {name}")
        path = root
        for part in relative.parts:
            path = path / part
            if path.is_symlink():
                raise ValueError(f"symlink in evidence path: {name}")
        if not path.is_file() or not path.resolve().is_relative_to(root):
            raise ValueError(f"missing or unsafe evidence file: {name}")
        digest = hashlib.sha256()
        actual_size = 0
        with path.open("rb") as f:
            for chunk in iter(lambda: f.read(1024 * 1024), b""):
                digest.update(chunk)
                actual_size += len(chunk)
        if actual_size != size or digest.hexdigest() != expected:
            raise ValueError(f"evidence size or SHA-256 mismatch: {name}")
        verified.append({"path": name, "bytes": size, "sha256": expected})
    return verified


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--root", type=Path, required=True)
    args = parser.parse_args()
    try:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
        records = verify_files(manifest, args.root)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Evidence verification failed: {exc}\n")
    print(json.dumps({"local_files_verified": len(records),
                      "remote_storage_or_scientific_validity_verified": False}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
