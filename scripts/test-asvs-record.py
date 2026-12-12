#!/usr/bin/env python3
"""Test skills/secure-code/scripts/asvs_record.py end to end in a temporary folder."""
import glob
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SCRIPT = os.path.join(ROOT, "skills", "secure-code", "scripts", "asvs_record.py")
CHAPTERS = os.path.join(ROOT, "skills", "secure-code", "references", "asvs")


def run(*args):
    done = subprocess.run([sys.executable, "-I", "-B", SCRIPT, *args], capture_output=True, text=True)
    return done.returncode, done.stdout + done.stderr


expected = 0
for chapter in glob.glob(os.path.join(CHAPTERS, "V*.md")):
    with open(chapter, encoding="utf-8") as handle:
        expected += len(re.findall(r"^\| \*\*\d+\.\d+\.\d+\*\* \| .* \| [12] \|\s*$", handle.read(), re.M))

failures = []


def expect(name, condition, detail=""):
    print(("ok   " if condition else "FAIL ") + name + ("" if condition else f"\n     {detail}"))
    if not condition:
        failures.append(name)


with tempfile.TemporaryDirectory() as folder:
    record = os.path.join(folder, "docs", "asvs-record.md")
    code, out = run("init", record, "--level", "2")
    expect("init creates the record", code == 0 and os.path.isfile(record), out)
    code, out = run("init", record)
    expect("init never overwrites", code != 0, out)
    code, out = run("check", record)
    expect(f"check counts all {expected} requirements at level 2 as undecided", code == 0 and f"undecided {expected}" in out, out)

    code, out = run("set", record, "V17", "--applies", "no", "--reason", "No WebRTC")
    expect("set prints the status of the whole record", code == 0 and "does not apply" in out and "undecided" in out, out)
    code, out = run("set", record, "6.2.1", "--applies", "yes", "--reason", "Password login", "--status", "met")
    expect("set reports met without evidence", "met without evidence" in out, out)
    code, out = run("check", record)
    expect("check fails on met without evidence", code == 1, out)
    code, out = run("set", record, "6.2.1", "--applies", "yes", "--reason", "Password login", "--status", "met", "--evidence", "tests/test_auth.py")
    code, out = run("check", record)
    expect("check passes once evidence is given", code == 0 and "met 1" in out, out)

    before = open(record, encoding="utf-8").read()
    code, out = run("set", record, "V99", "--applies", "no", "--reason", "x")
    expect("an unknown selector fails and changes nothing", code != 0 and open(record, encoding="utf-8").read() == before, out)

    code, out = run("init", "/proc/nowhere/record.md")
    expect("an unwritable path gives a clean error", code != 0 and "Cannot write" in out and "Traceback" not in out, out)

print("\nAll checks passed." if not failures else f"\n{len(failures)} failed.")
sys.exit(1 if failures else 0)
