"""Entry program for the mom-learned-to-text one-liner bounty.

Writes one mom text to entry.txt in the output directory. The joke:
mom's caps-lock confession of a favorite child lands in the family
group chat, and the brother is already typing back.
"""

import os
from pathlib import Path

TEXT_LINE = (
    "DO NOT TELL YOUR BROTHER, BUT YOU'RE MY FAVORITE. WAIT. "
    "WHY IS HE TYPING BACK? LOVE, MOM"
)

ENCODING = "utf-8"


def output_path():
    """Resolve where entry.txt belongs for this run."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def render_line():
    """Return the text line exactly as the judge will read it.

    The gate counts characters of the file content, so the line is
    returned stripped and the caller adds the single trailing newline.
    """
    return TEXT_LINE.strip()


def write_entry():
    """Emit the text line as UTF-8 text with a trailing newline."""
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(render_line() + "\n", encoding=ENCODING)


if __name__ == "__main__":
    write_entry()
