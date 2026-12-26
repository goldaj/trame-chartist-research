"""Compile research and tooling without imports, preserving frozen failed drafts."""
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Immutable, superseded drafts. Never run these or silently exclude a subtree.
DRAFTS = {
    "research/token_grammar/consensusghost_h1_1072.py":
        ("552b525e963cd6fc4cba774ad263c9b2aafa2938a7a48c0a9f8e41d8a507d4fc", 87),
    "research/token_grammar/periodic_landing_collision_d1_1086.py":
        ("ab208047b4f9793e2c377aa5dc961c6cd59ef120ee924e4379dbcc2bcc6af450", 1),
}


def check(root):
    paths = {p.relative_to(root).as_posix()
             for folder in ("research", "tools") for p in (root / folder).rglob("*.py")}
    for name in DRAFTS:
        if name not in paths or name[:-3] + "_v2.py" not in paths:
            raise ValueError(f"{name}: missing frozen draft or its corrected version")
    for name in sorted(paths):
        source = (root / name).read_bytes()
        if name not in DRAFTS:
            compile(source, name, "exec", dont_inherit=True)
            continue
        expected, line = DRAFTS[name]
        # Git stores LF. Windows worktrees may use CRLF.
        if sha256(source.replace(b"\r\n", b"\n")).hexdigest() != expected:
            raise ValueError(f"{name}: frozen draft changed")
        try:
            compile(source, name, "exec", dont_inherit=True)
        except SyntaxError as exc:
            if exc.lineno != line:
                raise
            print(f"Verified superseded draft: {name}, original syntax error on line {line}")
        else:
            raise ValueError(f"{name}: review unexpected change in syntax status")
    print(f"{len(paths) - len(DRAFTS)} files compiled, {len(DRAFTS)} frozen drafts verified")


if __name__ == "__main__":
    check(ROOT)
