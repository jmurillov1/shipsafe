#!/usr/bin/env python3
"""Build the release archives in dist/.

Usage: build-dist.py [--version X.Y.Z-rc.N]
With --version, the manifests inside the archives carry that version (for a
release candidate); the files in the repository are not changed.

shipsafe-<version>.zip       the whole plugin (Claude Code manifests, both skills)
<skill>-<version>.zip        one skill, folder named after the skill, for any agent
SHA256SUMS                   checksums of the archives

Each skill is checked against the Agent Skills rules before it is packed.
The archives are reproducible: same files, same bytes.
"""
import hashlib
import json
import os
import re
import sys
import zipfile

ROOT = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
DIST = os.path.join(ROOT, "dist")
STAMP = (2026, 1, 1, 0, 0, 0)
SKIP_DIRS = {"__pycache__", ".git", "dist", "evals"}
SKIP_FILES = {".DS_Store"}
PLUGIN_ITEMS = [".claude-plugin", "plugin.json", "skills", "scripts/install.sh", "LICENSE", "README.md", "INSTALL.md", "CHANGELOG.md"]


def files_under(path):
    for base, dirs, names in os.walk(path):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in sorted(names):
            if name not in SKIP_FILES and not name.endswith(".pyc"):
                yield os.path.join(base, name)


def validate(skill_dir):
    """The same rules as scripts/lint-skills.py."""
    import importlib.util
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("lint_skills", os.path.join(ROOT, "scripts", "lint-skills.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.lint_skill(skill_dir)


def write_zip(path, entries, version=None):
    """entries: (absolute file, name inside the archive)."""
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
        for source, name in entries:
            info = zipfile.ZipInfo(name, STAMP)
            info.external_attr = (0o755 if os.access(source, os.X_OK) else 0o644) << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            with open(source, "rb") as handle:
                data = handle.read()
            if version and name.endswith(("plugin.json")) and name.count("/") <= 2:
                document = json.loads(data)
                if "version" in document:
                    document["version"] = version
                    data = (json.dumps(document, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
            archive.writestr(info, data)


def main():
    with open(os.path.join(ROOT, "plugin.json"), encoding="utf-8") as handle:
        manifest = json.load(handle)
    plugin = manifest["name"]
    version = manifest["version"]
    if len(sys.argv) == 3 and sys.argv[1] == "--version":
        version = sys.argv[2]
        if not re.fullmatch(r"\d+\.\d+\.\d+(-rc\.\d+)?", version):
            sys.exit(f"Invalid version: {version}")
    elif len(sys.argv) != 1:
        sys.exit(__doc__)
    skills = sorted(d for d in os.listdir(os.path.join(ROOT, "skills"))
                    if os.path.isfile(os.path.join(ROOT, "skills", d, "SKILL.md")))
    problems = [p for s in skills for p in validate(os.path.join(ROOT, "skills", s))]
    if problems:
        sys.exit("\n".join(problems))

    os.makedirs(DIST, exist_ok=True)
    for old in os.listdir(DIST):
        os.remove(os.path.join(DIST, old))

    entries = []
    for item in PLUGIN_ITEMS:
        full = os.path.join(ROOT, item)
        if os.path.isdir(full):
            entries += [(f, os.path.relpath(f, ROOT)) for f in files_under(full)]
        elif os.path.isfile(full):
            entries.append((full, item))
    write_zip(os.path.join(DIST, f"{plugin}-{version}.zip"), [(f, f"{plugin}/{n}") for f, n in entries], version)

    for skill in skills:
        base = os.path.join(ROOT, "skills", skill)
        write_zip(os.path.join(DIST, f"{skill}-{version}.zip"),
                  [(f, f"{skill}/{os.path.relpath(f, base)}") for f in files_under(base)])

    lines = []
    for name in sorted(os.listdir(DIST)):
        with open(os.path.join(DIST, name), "rb") as handle:
            lines.append(f"{hashlib.sha256(handle.read()).hexdigest()}  {name}")
    with open(os.path.join(DIST, "SHA256SUMS"), "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")
    print("\n".join(lines))


main()
