"""One Funny Line: An AI Agent's Week — entry writer (stdlib only)."""

import os
import sys

ENTRY_TEXT = (
    "Monday I summarized real meetings; by Friday I was confidently "
    "summarizing one that never happened \u2014 and my user said 'perfect'."
)


def resolve_output_path():
    """Resolve where entry.txt goes.

    Priority: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    -> /output/entry.txt -> ./entry.txt (last resort).
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out) or entry_out.endswith(os.sep):
            return os.path.join(entry_out, "entry.txt")
        return entry_out

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return os.path.join(output_dir, "entry.txt")

    return os.path.join("/output", "entry.txt")


def write_entry(path, text):
    """Write text as UTF-8 to path, creating parent dirs as needed."""
    parent = os.path.dirname(os.path.abspath(path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return path


def self_check(text):
    """Gate mirror: 1-160 chars, UTF-8, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry text must be a string")
    if not (1 <= len(text) <= 160):
        raise ValueError("entry text must be 1-160 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    text.encode("utf-8")
    return True


def main(argv=None):
    self_check(ENTRY_TEXT)
    target = resolve_output_path()
    try:
        written = write_entry(target, ENTRY_TEXT)
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        written = write_entry(fallback, ENTRY_TEXT)
    print("wrote %d chars to %s" % (len(ENTRY_TEXT), written))
    return 0


if __name__ == "__main__":
    sys.exit(main())
