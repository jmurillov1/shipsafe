#!/usr/bin/env python3
"""Check the evaluation cases without calling any model.

For every case: name equal to its folder, schema_version, a prompt, at least one
grader with a type, and a fixture that is valid shell and, when it creates tests,
whose tests pass before the agent touches anything.

For every skill: at least 3 activation cases where it must fire, 2 where it must
stay silent, and 1 behavioral case (a non-activation case tagged with the skill).
"""
import glob
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
EVALS = os.path.join(ROOT, "evals")
problems = []


def read(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return dict(re.findall(r"^([a-z_]+):[ \t]*(.*)$", match[1], re.M)) if match else None


skills = sorted(os.path.basename(d) for d in glob.glob(os.path.join(ROOT, "skills", "*")) if os.path.isdir(d))
coverage = {s: {"positive": 0, "negative": 0, "behavioral": 0} for s in skills}
cases = sorted(d for d in glob.glob(os.path.join(EVALS, "*")) if os.path.isfile(os.path.join(d, "case.yaml")))

for case in cases:
    folder = os.path.basename(case)
    text = read(os.path.join(case, "case.yaml"))
    name = re.search(r"^name: (\S+)$", text, re.M)
    if not name or name[1] != folder:
        problems.append(f"{folder}: name must equal the folder")
    if 'schema_version: "1.1"' not in text:
        problems.append(f"{folder}: schema_version \"1.1\" is missing")
    if not re.search(r"^  prompt: .+$", text, re.M):
        problems.append(f"{folder}: no prompt")
    tags_match = re.search(r"^tags: \[(.*)\]$", text, re.M)
    tags = [t.strip() for t in tags_match[1].split(",")] if tags_match else []
    graders = sorted(glob.glob(os.path.join(case, "graders", "*.md")))
    if not graders:
        problems.append(f"{folder}: no graders")
    for grader in graders:
        fields = frontmatter(read(grader))
        if not fields or "type" not in fields:
            problems.append(f"{folder}/graders/{os.path.basename(grader)}: no frontmatter type")
            continue
        if fields["type"] == "tool_used" and fields.get("tool") == "Skill" and "activation" in tags:
            target = re.search(r"\(\?:\[\\w-\]\+:\)\?([a-z0-9-]+)", fields.get("input_match", ""))
            if target and target[1] in coverage:
                silent = fields.get("max") == "0"
                coverage[target[1]]["negative" if silent else "positive"] += 1
    if "activation" not in tags:
        for skill in skills:
            if skill in tags:
                coverage[skill]["behavioral"] += 1
    script = re.search(r"scaffold_script: (\S+)", text)
    if script:
        fixture = os.path.join(case, script[1])
        if not os.path.isfile(fixture):
            problems.append(f"{folder}: scaffold_script {script[1]} is missing")
            continue
        if subprocess.run(["bash", "-n", fixture]).returncode != 0:
            problems.append(f"{folder}: {script[1]} is not valid shell")
            continue
        with tempfile.TemporaryDirectory() as work:
            built = subprocess.run(["bash", fixture], cwd=work, capture_output=True, text=True, env={"PATH": os.environ["PATH"], "HOME": work})
            if built.returncode != 0:
                problems.append(f"{folder}: the fixture fails to build: {built.stderr.strip()[:120]}")
            elif glob.glob(os.path.join(work, "**", "test*.py"), recursive=True):
                ran = subprocess.run([sys.executable, "-B", "-m", "unittest", "-q"], cwd=work, capture_output=True, text=True)
                if ran.returncode != 0:
                    problems.append(f"{folder}: the fixture's own tests fail before any change: {ran.stderr.strip()[-160:]}")

for skill, counts in coverage.items():
    for kind, needed in (("positive", 3), ("negative", 2), ("behavioral", 1)):
        if counts[kind] < needed:
            problems.append(f"skill {skill}: {counts[kind]} {kind} cases, needs {needed}")

print("\n".join(problems) if problems else f"{len(cases)} cases are valid. Coverage: " + "; ".join(f"{s} {c['positive']}/{c['negative']}/{c['behavioral']}" for s, c in coverage.items()) + " (fire/silent/behavioral).")
sys.exit(1 if problems else 0)
