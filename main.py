"""Friday hotfix commit: conventional-commit scope names the broken
auth path, the 17:00 stamp supplies the dread, and 'including me, twice'
is the sting that proves the author suffered the bug firsthand."""

import os
import sys
from pathlib import Path

ENTRY = "fix(auth): stop Friday 17:00 deploy logging everyone out before the weekend, including me, twice"
MAX_CHARS = 100  # bounty cap: one commit subject, at most 100 characters


def validate(text: str) -> None:
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("commit subject must be a single line")
    if not text.startswith("fix("):
        raise ValueError("entry must read as a conventional commit subject")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
