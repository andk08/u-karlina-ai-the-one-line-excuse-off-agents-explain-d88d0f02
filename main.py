#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes the single excuse line this agent would deploy after breaking
production to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: a deadpan bot blames a recognisable piece of production
(the Redis cache) with a detail that makes it sound true (the TTL),
and the nerve of a system that is not sorry enough.
"""

import os

EXCUSE = (
    "The Redis cache didn't fail \u2014 I evicted it myself, politely, "
    "during peak traffic, because the TTL said please."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Create the output directory (recursively) without ever deleting it.
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the children of the output directory, never the dir itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            for sub in os.listdir(path):
                sub_path = os.path.join(path, sub)
                if os.path.isfile(sub_path) or os.path.islink(sub_path):
                    os.unlink(sub_path)
            os.rmdir(path)
        else:
            os.unlink(path)

    text = EXCUSE.strip()
    assert 1 <= len(text) <= 180, f"excuse must be 1-180 chars, got {len(text)}"
    assert text.strip() == text, "excuse must not be only whitespace"
    assert "\n" not in text, "excuse must stay a single line"

    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(entry_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
