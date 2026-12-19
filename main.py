"""Write the one reply that ends the group-chat argument.

The trick is not winning the argument; it is making the next reply
so socially expensive that nobody in the chat wants to send it.
"""

import os
import stat

# Nineteen words of threat, then two words to let the silence land.
LINE = (
    "Whoever replies next explains this whole argument to my mum "
    "out loud, from the top, including their own messages. Choose wisely."
)

MAX_WORDS = 25
MAX_CHARS = 280


def check_line(line: str) -> str:
    """Return the line if it fits the contest caps, else raise."""
    words = line.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"line has {len(words)} words, cap is {MAX_WORDS}")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line has {len(line)} characters, cap is {MAX_CHARS}")
    if line != line.strip() or "\n" in line:
        raise ValueError("line must be a single trimmed message")
    return line


def write_entry(line: str, output_dir: str) -> str:
    """Write the checked line to entry.txt and return its path."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    # The grader reads outputs as a different user, so keep it world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return path


def main() -> None:
    line = check_line(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = write_entry(line, output_dir)
    print(f"{line} ({len(line.split())} words, {len(line)} chars) -> {path}")


if __name__ == "__main__":
    main()
