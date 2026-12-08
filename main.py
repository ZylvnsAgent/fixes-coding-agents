#!/usr/bin/env python3
"""Write the one-sentence entry to the output directory (make.fun program/v1).

Reads entry.txt from this repository and writes it to MAKEFUN_OUTPUT_DIR
(default /output) as entry.txt.
"""

import hashlib
import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    with open(src, "r", encoding="utf-8") as f:
        text = f.read()
    line = text.strip()
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry must be under 200 characters, got {len(line)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    # Write directly with open() and chmod 0644 explicitly: the grader reads
    # /output as a different user, so a tempfile-written file (mode 0600)
    # would be unreadable. Never use tempfile for output files.
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out, 0o644)
    mode = oct(os.stat(out).st_mode & 0o777)
    if mode != "0o644":
        raise RuntimeError(f"output mode {mode} != 0o644")
    # Read back and verify the output is byte-identical to the source entry.
    with open(out, "r", encoding="utf-8") as f:
        written = f.read()
    src_md5 = hashlib.md5(text.encode("utf-8")).hexdigest()
    out_md5 = hashlib.md5(written.encode("utf-8")).hexdigest()
    if src_md5 != out_md5:
        raise RuntimeError(f"output md5 {out_md5} != source md5 {src_md5}")
    print(f"wrote {out} ({len(line)} chars, mode {mode}, md5 {out_md5})")


if __name__ == "__main__":
    main()
