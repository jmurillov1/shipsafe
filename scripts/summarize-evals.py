#!/usr/bin/env python3
"""Summarize one or more `claude plugin eval --json` result files.

Per case and arm: score, turns, errors (usage-limit errors counted apart from
real failures), how many runs fired a skill, passes per grader, and the ASVS
identifiers (`v5.0.0-x.y.z`) cited in the final answers that do not exist in the
bundled chapters. Reads the saved traces, so run it before deleting them.

Usage: summarize-evals.py RESULT.json [RESULT.json ...]
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
KNOWN = set()
for chapter in glob.glob(os.path.join(ROOT, "skills", "secure-code", "references", "asvs", "V*.md")):
    with open(chapter, encoding="utf-8") as handle:
        KNOWN |= set(re.findall(r"^\| \*\*(\d+\.\d+\.\d+)\*\* \|", handle.read(), re.M))


def events(path):
    try:
        with open(path, encoding="utf-8") as handle:
            for line in handle:
                try:
                    yield json.loads(line)
                except ValueError:
                    continue
    except OSError:
        return


def trace_facts(path):
    """(final answer, skill calls) from a saved trace, or None when the trace is gone."""
    if not os.path.isfile(path):
        return None
    final, skills = "", 0
    for event in events(path):
        if event.get("type") == "result":
            final = event.get("result", "") or ""
        message = event.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        for part in content if isinstance(content, list) else []:
            if isinstance(part, dict) and part.get("type") == "tool_use" and part.get("name") == "Skill":
                skills += 1
    return final, skills


def summarize(path):
    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)
    meta_path = os.path.join(os.path.dirname(path), "meta.json")
    meta = ""
    if os.path.isfile(meta_path):
        with open(meta_path, encoding="utf-8") as handle:
            info = json.load(handle)
        meta = f" model={info.get('model')} claude={info.get('claude_version')} commit={info.get('commit')}"
    print(f"##### {os.path.basename(path)}: {data['costUsd']:.2f} USD, partial={data['partial']}, Claude Code {data.get('claudeVersion')}{meta}")
    for case in data["cases"]:
        scores = {k: round(v, 2) for k, v in case["aggregates"].items() if k in ("score", "scoreWithout", "delta")}
        print(f"== {case['name']} {scores}")
        for arm, runs in case["arms"].items():
            passes, errors, limits, turns, cited, fired, missing = {}, 0, 0, [], 0, 0, 0
            invented = set()
            for run in runs:
                turns.append(run["turns"])
                if run.get("error"):
                    errors += 1
                    limits += "limit" in str(run["error"])
                for grader in run["graders"]:
                    row = passes.setdefault(grader["name"], [0, 0, 0])
                    if "limit" in str(grader.get("explanation", "")):
                        row[2] += 1
                        continue
                    row[1] += 1
                    row[0] += bool(grader["passed"])
                facts = trace_facts(run["tracePath"])
                if facts is None:
                    missing += 1
                    continue
                final, skills = facts
                fired += skills > 0
                ids = re.findall(r"v5\.0\.0-(\d+\.\d+\.\d+)", final)
                cited += len(ids)
                invented |= {i for i in ids if i not in KNOWN}
            shown = " ".join(f"{k}:{v[0]}/{v[1]}" + (f"(+{v[2]} usage-limit)" if v[2] else "") for k, v in passes.items())
            print(f"   {arm:7} runs={len(runs)} turns={turns} errors={errors} (usage limit {limits}) skillFired={fired}/{len(runs) - missing} asvsCited={cited} nonexistent={sorted(invented)}" + (f"  [{missing} traces missing: skill and ASVS figures are incomplete]" if missing else ""))
            print(f"           {shown}")


if len(sys.argv) < 2:
    sys.exit(__doc__)
for result in sys.argv[1:]:
    summarize(result)
