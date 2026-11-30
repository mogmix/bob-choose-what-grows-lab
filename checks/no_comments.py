#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.14"
# dependencies = []
# ///

import sys
import tokenize
from pathlib import Path


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    src = root / "src"
    if not src.is_dir():
        print("src/: source directory not found", file=sys.stderr)
        return 1

    found_comments = False
    scan_failed = False
    for path in sorted(src.rglob("*.py")):
        relative = path.relative_to(root)
        try:
            with path.open("rb") as source:
                for token in tokenize.tokenize(source.readline):
                    if token.type == tokenize.COMMENT:
                        line, column = token.start
                        print(
                            f"{relative}:{line}:{column + 1}: comment not allowed",
                            file=sys.stderr,
                        )
                        found_comments = True
        except (OSError, SyntaxError, UnicodeError, tokenize.TokenError) as error:
            print(f"{relative}: could not scan: {error}", file=sys.stderr)
            scan_failed = True

    if found_comments:
        return 2  # Blocking Bob lifecycle hooks recognise this exit code.
    return 1 if scan_failed else 0


if __name__ == "__main__":
    sys.exit(main())
