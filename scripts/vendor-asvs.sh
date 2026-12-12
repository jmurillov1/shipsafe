#!/usr/bin/env bash
# Copy the ASVS chapters from an official release tag into the skills and check
# every requirement against the official CSV of the same release.
set -euo pipefail
cd "$(dirname "$0")/.."

tag=v5.0.0_release
dest=skills/secure-code/references/asvs
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

git -c advice.detachedHead=false clone -q --depth 1 --branch "$tag" \
  https://github.com/OWASP/ASVS.git "$work/asvs"

mkdir -p "$dest"
rm -f "$dest"/V*.md "$dest"/Appendix-*.md
for source in "$work"/asvs/5.0/en/0x[12]*-V*.md; do
  name=$(basename "$source")
  cp "$source" "$dest/${name#0x??-}"
done
cp "$work/asvs/LICENSE.md" "$dest/LICENSE.md"
cp "$work/asvs/5.0/en/0x92-Appendix-C_Cryptography.md" "$dest/Appendix-C-Cryptography.md"

python3 -I - "$work"/asvs/5.0/docs_en/*_en.csv "$dest" <<'EOF'
import collections, csv, glob, re, sys

csv_path, dest = sys.argv[1:]
with open(csv_path, encoding="utf-8-sig", newline="") as handle:
    official = {r["req_id"].lstrip("V"): (r["req_description"], r["L"]) for r in csv.DictReader(handle)}

row = re.compile(r"^\| \*\*(\d+\.\d+\.\d+)\*\* \| (.*) \| (\d) \|\s*$")
copied = {}
for path in glob.glob(f"{dest}/V*.md"):
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            match = row.match(line)
            if match:
                assert match[1] not in copied, f"duplicate {match[1]}"
                copied[match[1]] = (match[2], match[3])

def per_chapter(ids):
    return collections.Counter(int(i.split(".")[0]) for i in ids)

want, got = per_chapter(official), per_chapter(copied)
for chapter in sorted(want | got):
    print(f"V{chapter}: official {want[chapter]}, copied {got[chapter]}")
print(f"Total: official {len(official)}, copied {len(copied)}")

if set(official) != set(copied):
    sys.exit(f"Identifier mismatch: {sorted(set(official) ^ set(copied))}")
levels = [i for i in official if official[i][1] != copied[i][1]]
if levels:
    sys.exit(f"Level mismatch: {levels}")

def plain(text):
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return " ".join(re.sub(r"[*`_\\]", "", text).split())

texts = [i for i in official if plain(official[i][0]) != plain(copied[i][0])]
print(f"Requirement text differing from the CSV (ignoring Markdown marks): {len(texts)} {texts}")
EOF

python3 -I scripts/build-asvs-index.py
python3 -I scripts/build-top10-asvs.py

# Each skill is self-contained, so secure-design carries the same copies.
design=skills/secure-design
rm -rf "$design/references/asvs"
cp -r "$dest" "$design/references/asvs"
mkdir -p "$design/scripts"
cp skills/secure-code/scripts/asvs_record.py "$design/scripts/"
cp skills/secure-code/references/applicability.md skills/secure-code/references/top10-asvs.md skills/secure-code/references/asvs-index.md "$design/references/"
echo "Copied the shared files to $design"
