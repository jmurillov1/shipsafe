#!/usr/bin/env python3
"""Keep a record of which ASVS 5.0.0 requirements apply to a project, and why.

init  FILE --level 2                      create the record (never overwrites)
set   FILE SELECTOR... --applies yes|no --reason TEXT [--status S] [--evidence TEXT]
check FILE                                validate and summarize (every `set` also prints this summary)

A selector is a chapter (V6), a section (6.2) or a requirement (6.2.1).
"""
import argparse
import glob
import os
import re
import sys

CHAPTERS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "asvs")
APPLIES = ("yes", "no", "tbd")
STATUSES = ("met", "not met", "unverified", "n/a")
ROW = re.compile(r"^\| (\d+\.\d+\.\d+) \|")


def key(identifier):
    return [int(part) for part in identifier.split(".")]


def requirements():
    found = {}
    for path in glob.glob(os.path.join(CHAPTERS, "V*.md")):
        with open(path, encoding="utf-8") as handle:
            lines = handle.read().splitlines()
        chapter = lines[0].lstrip("# ")
        for line in lines:
            match = re.match(r"\| \*\*(\d+\.\d+\.\d+)\*\* \| (.*) \| (\d) \|\s*$", line)
            if match:
                found[match[1]] = (chapter, match[2], int(match[3]))
    if not found:
        sys.exit(f"No ASVS chapters in {CHAPTERS}")
    return found


def cell(text):
    return " ".join(text.split()).replace("|", "\\|")


def cells(line):
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]


def init(args):
    if os.path.exists(args.file):
        sys.exit(f"{args.file} exists; edit it instead.")
    out = [
        "# ASVS 5.0.0 applicability record",
        "",
        f"Level: {args.level}",
        "",
        "Applies: yes, no or tbd. Status: met, not met, unverified or n/a. Give a reason for every yes or no, and evidence for every met.",
        "",
        "Requirement text: OWASP ASVS 5.0.0, CC BY-SA 4.0.",
    ]
    chapter = None
    for identifier, (name, text, level) in sorted(requirements().items(), key=lambda item: key(item[0])):
        if level > args.level:
            continue
        if name != chapter:
            chapter = name
            out += ["", f"## {name}", "", "| ID | L | Requirement | Applies | Reason | Status | Evidence |",
                    "| --- | --- | --- | --- | --- | --- | --- |"]
        out.append(f"| {identifier} | {level} | {text.replace('|', chr(92) + '|')} | tbd |  | unverified |  |")
    try:
        os.makedirs(os.path.dirname(os.path.abspath(args.file)), exist_ok=True)
        with open(args.file, "w", encoding="utf-8") as handle:
            handle.write("\n".join(out) + "\n")
    except OSError as error:
        sys.exit(f"Cannot write {args.file}: {error.strerror}")
    print(f"Created {args.file}. Decide each requirement with `set`; every `set` prints the status of the whole record.")


def selected(identifier, selector):
    selector = selector.lstrip("Vv")
    return identifier == selector or identifier.startswith(selector + ".")


def update(args):
    with open(args.file, encoding="utf-8") as handle:
        lines = handle.read().split("\n")
    changed, used = 0, set()
    for number, line in enumerate(lines):
        match = ROW.match(line)
        hits = [s for s in args.selectors if match and selected(match[1], s)]
        if not hits:
            continue
        used.update(hits)
        row = cells(line)
        row[3], row[4] = args.applies, cell(args.reason)
        if args.applies == "no":
            row[5], row[6] = "n/a", ""
        if args.status:
            row[5] = args.status
        if args.evidence:
            row[6] = cell(args.evidence)
        lines[number] = "| " + " | ".join(row) + " |"
        changed += 1
    missing = [s for s in args.selectors if s not in used]
    if missing:
        sys.exit(f"Nothing changed. Not in the record: {', '.join(missing)} (unknown, or no requirements at this level)")
    with open(args.file, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines))
    print(f"Updated {changed} requirements. Status of the whole record (the same as `check`); report these counts when you finish:")
    report("\n".join(lines))


def summarize(text):
    """Validate a record. Returns (level, problems, counts)."""
    known = requirements()
    declared = re.search(r"^Level: ([123])$", text, re.M)
    if not declared:
        sys.exit("The record has no 'Level:' line.")
    level = int(declared[1])
    errors, seen, counts = [], set(), {}
    for line in text.split("\n"):
        match = ROW.match(line)
        if not match:
            continue
        identifier, row = match[1], cells(line)
        if identifier not in known or len(row) != 7:
            errors.append(f"{identifier}: unknown identifier or broken row")
            continue
        seen.add(identifier)
        applies, reason, status, evidence = row[3], row[4], row[5], row[6]
        if applies not in APPLIES or status not in STATUSES:
            errors.append(f"{identifier}: invalid value '{applies}' / '{status}'")
        if applies != "tbd" and not reason:
            errors.append(f"{identifier}: no reason")
        if status == "met" and not evidence:
            errors.append(f"{identifier}: met without evidence")
        if applies == "no" and status != "n/a":
            errors.append(f"{identifier}: does not apply but status is '{status}'")
        label = {"no": "does not apply", "tbd": "undecided"}.get(applies, status)
        counts[label] = counts.get(label, 0) + 1
    for identifier in sorted((i for i, v in known.items() if v[2] <= level and i not in seen), key=key):
        errors.append(f"{identifier}: missing from the record")
    return level, errors, counts


def report(text):
    level, errors, counts = summarize(text)
    for error in errors:
        print(error)
    print(f"Level {level}: " + ", ".join(f"{label} {count}" for label, count in sorted(counts.items())))
    return errors


def check(args):
    with open(args.file, encoding="utf-8") as handle:
        sys.exit(1 if report(handle.read()) else 0)


parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
commands = parser.add_subparsers(dest="command", required=True)
sub = commands.add_parser("init")
sub.add_argument("file")
sub.add_argument("--level", type=int, choices=(1, 2, 3), default=2)
sub.set_defaults(run=init)
sub = commands.add_parser("set")
sub.add_argument("file")
sub.add_argument("selectors", nargs="+")
sub.add_argument("--applies", choices=APPLIES, required=True)
sub.add_argument("--reason", required=True)
sub.add_argument("--status", choices=STATUSES)
sub.add_argument("--evidence")
sub.set_defaults(run=update)
sub = commands.add_parser("check")
sub.add_argument("file")
sub.set_defaults(run=check)
arguments = parser.parse_args()
arguments.run(arguments)
