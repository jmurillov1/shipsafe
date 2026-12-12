#!/usr/bin/env bash
# Report whether a newer edition of a standard exists. Reads only; edits nothing.
# Exit status: 0 current, 1 newer edition found, 2 could not check.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -I - skills/secure-code/references/standards.md <<'PY'
import json, re, sys, urllib.request

def get(url):
    request = urllib.request.Request(url, headers={"User-Agent": "standards-check"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8", "replace")

def listing(repo, path=""):
    return [item["name"] for item in json.loads(get(f"https://api.github.com/repos/{repo}/contents/{path}"))]

def years(names):
    return max(n for n in names if re.fullmatch(r"20\d\d", n))

def asvs():
    releases = json.loads(get("https://api.github.com/repos/OWASP/ASVS/releases?per_page=20"))
    tags = [re.match(r"v(\d+\.\d+\.\d+)", r["tag_name"]) for r in releases if not r["prerelease"]]
    return max((m[1] for m in tags if m), key=lambda v: tuple(map(int, v.split("."))))

latest = {
    "OWASP Top 10": lambda: years(listing("OWASP/Top10")),
    "OWASP ASVS": asvs,
    "OWASP API Security Top 10": lambda: years(listing("OWASP/API-Security", "editions")),
    "OWASP Top 10 for LLM Applications": lambda: max(re.findall(r"top-10-for-llm-applications-(20\d\d)/",
        get("https://genai.owasp.org/llm-top-10/") + get("https://genai.owasp.org/top-10-for-llm-applications-2026/"))),
}

pinned = dict(re.findall(r"^\| (OWASP[^|]+?) \| ([\d.]+) \|", open(sys.argv[1], encoding="utf-8").read(), re.M))
status = 0
for name, find in latest.items():
    try:
        found = find()
    except Exception as error:
        print(f"UNKNOWN  {name}: {error}")
        status = max(status, 2)
        continue
    if found == pinned[name]:
        print(f"OK       {name} {found}")
    else:
        print(f"NEWER    {name}: pinned {pinned[name]}, published {found}")
        status = status or 1
sys.exit(status)
PY
