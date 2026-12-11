"""Make.fun competition entry: Funniest excuse for being late involving a pet and technology.

This script validates and exports the winning excuse string to the configured output directory.
"""

import os
from pathlib import Path

MAX_CHARS = 200
ENTRY_TEXT = """My Roomba trapped me in the hallway by weaponizing my cat's laser pointer, and negotiations over boundary lines are ongoing."""


def main() -> None:
    # Ensure entry text meets character limit and formatting expectations
    assert isinstance(ENTRY_TEXT, str) and 1 <= len(ENTRY_TEXT) <= MAX_CHARS, "Entry text must be between 1 and 200 characters"
    output_dir = Path(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_file = output_dir / 'entry.txt'
    entry_file.write_text(ENTRY_TEXT, encoding='utf-8')
    entry_file.chmod(0o644)
    print(len(ENTRY_TEXT))


if __name__ == '__main__':
    main()
