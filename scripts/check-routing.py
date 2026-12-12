#!/usr/bin/env python3
"""Offline, free approximation of how the skill descriptions route the activation prompts.

It ranks the skill descriptions against each prompt of evals/activation-* with a
simple word-overlap score and compares the result with what the case expects.

Calibration (2026-12-12, 60 prompt and description pairs with known live results,
see evals/skill-impact.md): it flagged all 4 prompts that failed on the real
router, and also 17 of the 56 prompts that passed. Treat every line as a hint to
look at a description, never as a failure. The only error is two skills whose
descriptions are almost the same.
"""
import collections
import glob
import json
import math
import os
import re
import sys

ROOT = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
STOP = set("a an the to of and or for in on at is are be it this that with as by from your you we our can do does not no use when whenever even if than then so i my me how what which into over about code".split())
THRESHOLD = 0.15
COLLISION_ERROR = 0.75
COLLISION_WARNING = 0.5


def tokens(text):
    out = []
    for word in re.findall(r"[a-z0-9]+", text.lower()):
        if word in STOP or len(word) < 3:
            continue
        for suffix in ("ing", "ed", "es", "s"):
            if word.endswith(suffix) and len(word) - len(suffix) >= 4:
                word = word[: -len(suffix)]
                break
        out.append(word)
    return out


def descriptions():
    found = {}
    for path in sorted(glob.glob(os.path.join(ROOT, "skills", "*", "SKILL.md"))):
        with open(path, encoding="utf-8") as handle:
            found[os.path.basename(os.path.dirname(path))] = re.search(r"^description: (.*)$", handle.read(), re.M)[1]
    return found


def prompts(skills):
    """(case, prompt, expected skill or 'none') for every activation case."""
    for case in sorted(glob.glob(os.path.join(ROOT, "evals", "activation-*"))):
        with open(os.path.join(case, "case.yaml"), encoding="utf-8") as handle:
            prompt = json.loads(re.search(r'^  prompt: (".*")$', handle.read(), re.M)[1])
        expected = "none"
        for grader in glob.glob(os.path.join(case, "graders", "*.md")):
            with open(grader, encoding="utf-8") as handle:
                text = handle.read()
            target = re.search(r"\(\?:\[\\w-\]\+:\)\?([a-z0-9-]+)", text)
            if target and target[1] in skills and "max: 0" not in text:
                expected = target[1]
        yield os.path.basename(case), prompt, expected


def main():
    skills = descriptions()
    docs = [set(tokens(d)) for d in skills.values()]
    cases = list(prompts(skills))
    docs += [set(tokens(p)) for _, p, _ in cases]
    idf = {w: math.log((1 + len(docs)) / (1 + sum(w in d for d in docs))) + 1 for d in docs for w in d}

    def score(prompt, description):
        query, doc = collections.Counter(tokens(prompt)), collections.Counter(tokens(description))
        return sum(query[w] * doc[w] * idf.get(w, 1.0) for w in query if w in doc) / (1 + math.log(1 + sum(doc.values())))

    disagreements = 0
    for name, prompt, expected in cases:
        scores = {skill: score(prompt, text) for skill, text in skills.items()}
        best = max(scores, key=scores.get)
        predicted = best if scores[best] > THRESHOLD else "none"
        if predicted != expected:
            disagreements += 1
            print(f"hint: {name}: the offline ranking says {predicted}, the case expects {expected}")
    print(f"{len(cases) - disagreements} of {len(cases)} prompts agree with the offline ranking (advisory).")

    names = sorted(skills)
    status = 0
    for i, first in enumerate(names):
        for second in names[i + 1:]:
            a, b = collections.Counter(tokens(skills[first])), collections.Counter(tokens(skills[second]))
            dot = sum(a[w] * b[w] for w in a)
            similarity = dot / (math.sqrt(sum(v * v for v in a.values())) * math.sqrt(sum(v * v for v in b.values())) or 1)
            label = "ERROR" if similarity >= COLLISION_ERROR else "warning" if similarity >= COLLISION_WARNING else "ok"
            print(f"{label}: descriptions of {first} and {second} are {similarity:.0%} similar")
            if similarity >= COLLISION_ERROR:
                status = 1
    return status


sys.exit(main())
