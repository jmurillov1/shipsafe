#!/usr/bin/env python3
"""Fail if a skill cites an ASVS requirement that does not exist in its bundled chapters.

Looks for `v5.0.0-x.y.z` in every Markdown file of each skill (outside the
chapters themselves) and Python script, and checks it against the requirements
in that skill's own references/asvs/ folder.
"""
import glob
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
problems, checked = [], 0
for skill in sorted(glob.glob(os.path.join(ROOT, "skills", "*"))):
    known = set()
    for chapter in glob.glob(os.path.join(skill, "references", "asvs", "V*.md")):
        with open(chapter, encoding="utf-8") as handle:
            known |= set(re.findall(r"^\| \*\*(\d+\.\d+\.\d+)\*\* \|", handle.read(), re.M))
    if not known:
        problems.append(f"{os.path.basename(skill)}: no ASVS chapters found")
        continue
    files = [f for pattern in ("**/*.md", "**/*.py") for f in glob.glob(os.path.join(skill, pattern), recursive=True)
             if os.sep + "asvs" + os.sep not in f]
    for path in sorted(files):
        with open(path, encoding="utf-8") as handle:
            for number, line in enumerate(handle, 1):
                for identifier in re.findall(r"v5\.0\.0-(\d+\.\d+\.\d+)", line):
                    checked += 1
                    if identifier not in known:
                        problems.append(f"{os.path.relpath(path, ROOT)}:{number}: v5.0.0-{identifier} does not exist")
print("\n".join(problems) if problems else f"All {checked} cited ASVS identifiers exist.")
sys.exit(1 if problems else 0)
