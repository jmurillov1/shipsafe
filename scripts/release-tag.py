#!/usr/bin/env python3
"""Decide the tag of a release.

Usage: release-tag.py rc|official < existing-tags
Reads plugin.json, and the existing tag names (or refs/tags/... lines) on stdin.
Prints two lines: the tag and the version to build. Exits 1 with a message when
the plugin version was already released and must be raised first.
"""
import json
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
mode = sys.argv[1] if len(sys.argv) == 2 else ""
if mode not in ("rc", "official"):
    sys.exit(__doc__)

with open(os.path.join(ROOT, "plugin.json"), encoding="utf-8") as handle:
    manifest = json.load(handle)
name, version = manifest["name"], manifest["version"]
if not re.fullmatch(r"\d+\.\d+\.\d+", version):
    sys.exit(f"plugin.json version '{version}' must be X.Y.Z; the rc suffix is added by the release.")

existing = {line.strip().removeprefix("refs/tags/") for line in sys.stdin if line.strip()}
official = f"{name}--v{version}"
if official in existing:
    sys.exit(f"{official} is already released. Raise the version in plugin.json and .claude-plugin/plugin.json, and add its CHANGELOG entry.")

if mode == "official":
    print(official)
    print(version)
else:
    numbers = [int(m[1]) for t in existing if (m := re.fullmatch(re.escape(official) + r"-rc\.(\d+)", t))]
    number = max(numbers, default=0) + 1
    print(f"{official}-rc.{number}")
    print(f"{version}-rc.{number}")
