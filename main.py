"""The Printer Finally Answers — one line in the printer's own voice.

Gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters.
"""

import os

ENTRY = "I have printed 47,213 pages without a thank you, so today I ate the one page you actually needed."

def main():
    # Enforce the gate before writing: a single line, 1-240 chars.
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
