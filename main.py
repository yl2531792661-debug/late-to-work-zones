"""Late-to-work excuse for a make.fun bounty.

Punctual in three time zones, betrayed by the fourth one.
Revised: chose the version a manager could actually be told.
"""
import os

ENTRY = (
    "I was on time in three time zones; unfortunately, "
    "work insisted on using the fourth."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 140
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
