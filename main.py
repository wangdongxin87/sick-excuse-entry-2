"""One Line: The Funniest Excuse for Calling in Sick.

Draft thinking: the flat "not feeling well" text is forgettable, so
the joke needs a specific scene and a witness who overreacts. A pet,
a roommate, or the thermometer can turn a sick day into a story,
and the closing beat should make staying home sound like someone
else's decision, not mine.
"""

import os

# Final: cat as judge and jailer in one beat; "until she clears me"
# closes the loop and makes tomorrow's absence her call too.
# Revision pass: kept the confession beat, tightened the lockdown.
LINE = (
    "Sorry, can't come in — I coughed once, my cat looked at me like "
    "I'd confessed to a crime, and now nobody leaves this apartment "
    "until she clears me."
)

MAX_CHARS = 160


def main() -> None:
    # Normalize whitespace so the entry is exactly one clean line,
    # whatever spacing the source string above happens to carry.
    line = " ".join(LINE.split())
    assert 0 < len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, limit {MAX_CHARS}"
    )
    assert "\n" not in line, "entry must stay on a single line"
    assert line == line.strip(), "entry must not have edge whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
