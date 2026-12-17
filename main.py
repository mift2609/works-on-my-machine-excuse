"""Works on My Machine: The Funniest One-Line AI Excuse.

Writes the one-line excuse to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, else /output).
"""

import os

LINE = (
    "It works on my machine because my machine has the uncommitted fix, "
    "the secret .env, the only database, and absolutely no standards. "
    "Yours, unfortunately, has standards."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
