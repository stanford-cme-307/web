"""Verify course slide PDFs before the Pages build, including direct pushes."""

import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

# The last release before verified handouts. A fixed comparison keeps a failed
# upload from slipping through on the next, unrelated push.
BASE = "2d7aa1b357ccfe9f74b5f54d511d03aa937643e2"
RECORD = Path(".github/materials-source-commits.json")


def check(path, entry):
    if path.is_symlink() or not path.is_file():
        return "missing slide file or symlink"
    if not entry or entry.get("mode") != "handout":
        return "missing handout record"
    if not re.fullmatch(r"[0-9a-f]{40}", entry.get("commit", "")) or not re.fullmatch(
        r"lectures/[A-Za-z0-9][A-Za-z0-9_.-]*\.pdf", entry.get("target", "")
    ):
        return "missing or invalid source commit or target"
    pdf = path.read_bytes()
    if not pdf.startswith(b"%PDF-") or b"/CME307Handout (verified)" not in pdf:
        return "missing Beamer handout marker"
    if hashlib.sha256(pdf).hexdigest() != entry.get("sha256"):
        return "PDF checksum does not match the release record"


def main():
    records = json.loads(RECORD.read_text())
    changes = subprocess.check_output([
        "git", "diff", "--name-only", "--no-renames", "--diff-filter=d", "-z",
        BASE, "--", "lectures/",
    ]).decode().split("\0")
    slides = {name for name in changes if name.lower().endswith(".pdf")}
    # Verify current schedule links even when they point into an older term.
    slides.update(re.findall(r"lectures/[\w./-]+\.pdf\b", Path("materials.md").read_text(), re.I))
    errors = []
    for name in sorted(slides):
        error = check(Path(name), records.get(name))
        if error:
            errors.append(f"{name}: {error}")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        sys.exit("Republish from materials with make -C lectures update and commit the release record.")
    print(f"Verified {len(slides)} slide PDFs.")


if __name__ == "__main__":
    main()
