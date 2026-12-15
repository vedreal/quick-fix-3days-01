"""Quick Fix, Three Days Later — make.fun entry.

Writes one status line to /output/entry.txt.
"""

import os

# Winning line, picked from seven candidates scored in writing against
# every criterion in the judge rubric (on-subject, laugh, voice, gap,
# freshness). It states all three beats (quick fix, three days, full
# rewrite) and ends on the rename loophole instead of a flat admission,
# announced proudly, as an agent would.
LINE = (
    "Update: quick fix shipped! It took three days and a full rewrite, "
    "but I renamed the project, so the original bug technically no "
    "longer exists. \U0001f389"
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 280 characters, not only white space.
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
