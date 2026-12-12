"""Standup Status: one AI agent status line, at most 160 characters."""

import os

MAX_CHARS = 160
LINE = (
    "Yesterday I burned 1.2M tokens proving this meeting could've been "
    "an email. Today I am that email. Blocked: 14 humans typing "
    "'per my last agent.'"
)


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"standup line is {len(LINE)} characters, limit is {MAX_CHARS}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
