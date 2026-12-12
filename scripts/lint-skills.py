#!/usr/bin/env python3
"""Check every skill against the Agent Skills rules.

Errors (exit 1): SKILL.md missing, frontmatter missing or with keys outside the
specification, name different from the folder or not kebab-case, description
empty, over 1024 characters or without a "use when" condition, a SKILL.md of
more than 500 lines, a Markdown link that points to a file that does not exist,
an empty subfolder.
"""
import glob
import os
import re
import sys

ROOT = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SPEC_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
KEBAB = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
USE_WHEN = re.compile(r"\buse (this )?when(ever)?\b", re.I)
LINK = re.compile(r"\]\((?!https?:|#|mailto:)([^)\s]+)\)")


def lint_skill(skill_dir):
    """Return the list of problems of one skill folder."""
    folder = os.path.basename(skill_dir)
    path = os.path.join(skill_dir, "SKILL.md")
    if not os.path.isfile(path):
        return [f"{folder}: SKILL.md is missing"]
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    front = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not front:
        return [f"{folder}: SKILL.md has no frontmatter"]
    problems = []
    fields = dict(re.findall(r"^([A-Za-z-]+):[ \t]*(.*)$", front[1], re.M))
    extra = sorted(set(fields) - SPEC_KEYS)
    if extra:
        problems.append(f"{folder}: frontmatter keys outside the specification: {', '.join(extra)}")
    name = fields.get("name", "")
    if name != folder:
        problems.append(f"{folder}: name '{name}' differs from the folder")
    if not KEBAB.fullmatch(name) or len(name) > 64:
        problems.append(f"{folder}: name '{name}' must be kebab-case and at most 64 characters")
    description = fields.get("description", "")
    if not 1 <= len(description) <= 1024:
        problems.append(f"{folder}: description must be 1 to 1024 characters, it has {len(description)}")
    elif not USE_WHEN.search(description):
        problems.append(f"{folder}: description has no 'Use when' condition")
    if text.count("\n") > 500:
        problems.append(f"{folder}: SKILL.md is over 500 lines")
    for sub in sorted(d for d in glob.glob(os.path.join(skill_dir, "*")) if os.path.isdir(d)):
        if not any(files for _, _, files in os.walk(sub)):
            problems.append(f"{folder}: empty folder {os.path.basename(sub)}/")
    for markdown in glob.glob(os.path.join(skill_dir, "**", "*.md"), recursive=True):
        if os.sep + "asvs" + os.sep in markdown:
            continue
        with open(markdown, encoding="utf-8") as handle:
            body = re.sub(r"```.*?```", "", handle.read(), flags=re.S)
        for target in LINK.findall(body):
            if not os.path.exists(os.path.join(os.path.dirname(markdown), target.split("#")[0])):
                problems.append(f"{os.path.relpath(markdown, ROOT)}: broken link {target}")
    return problems


def skill_dirs():
    return sorted(d for d in glob.glob(os.path.join(ROOT, "skills", "*")) if os.path.isdir(d))


def main():
    problems = [p for skill in skill_dirs() for p in lint_skill(skill)]
    print("\n".join(problems) if problems else f"{len(skill_dirs())} skills are valid.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
