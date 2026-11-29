"""Model/code provenance helpers; no market data or network access."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess

STATE_HASH_ALGORITHM = "sha256-torch-state-dict-v1"


def is_sha256(value):
    return isinstance(value, str) and len(value) == 64 and all(
        c in "0123456789abcdef" for c in value
    )


def model_state_sha256(model):
    """Hash sorted state_dict names, dtypes, shapes and exact CPU tensor bytes.

    Includes persistent buffers and parameters, not optimizer state. A hash
    identifies tensor content; retain actual checkpoint files separately.
    """
    import torch

    h = hashlib.sha256()
    h.update((STATE_HASH_ALGORITHM + "\n").encode("ascii"))
    for name, value in sorted(model.state_dict().items()):
        if not isinstance(value, torch.Tensor) or value.layout != torch.strided:
            raise TypeError("traceability requires dense tensor state")
        tensor = value.detach().cpu().contiguous()
        header = json.dumps([name, str(tensor.dtype), list(tensor.shape)],
                            ensure_ascii=True, separators=(",", ":")).encode("ascii")
        payload = tensor.reshape(-1).view(torch.uint8).numpy().tobytes()
        for block in (header, payload):
            h.update(len(block).to_bytes(8, "big"))
            h.update(block)
    return h.hexdigest()


def source_code_commit(root: Path, *, require_clean: bool):
    """Return a real Git SHA; never label a dirty checkout as real evidence."""
    def git(*args):
        return subprocess.run(
            ["git", "-C", str(root), *args], check=True,
            text=True, capture_output=True, timeout=10,
        ).stdout

    try:
        sha = git("rev-parse", "HEAD").strip()
        if len(sha) != 40 or any(c not in "0123456789abcdef" for c in sha):
            raise ValueError("invalid Git SHA")
        if require_clean and git("status", "--porcelain=v1", "--untracked-files=all").strip():
            raise RuntimeError("real research requires a clean Git checkout; keep outputs outside the clone")
        return sha
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        if require_clean:
            raise RuntimeError("real research requires a traceable clean Git checkout") from exc
        return "unavailable_fixture_only"
