"""Verify pinned text against GitHub or an explicitly supplied source mirror."""
import argparse
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import quote
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))["entries"]


def key(row):
    repo, commit, path = row["repo"], row["commit"], row["path"]
    if (not re.fullmatch(r"[a-zA-Z0-9_-][a-zA-Z0-9_.-]*", repo)
            or not re.fullmatch(r"[a-f0-9]{40}", commit)
            or any(p in ("", ".", "..") for p in path.split("/")) or "\\" in path):
        raise ValueError("invalid pinned path")
    return f"{repo}/{commit}/{path}"


def download(name):
    url = "https://raw.githubusercontent.com/bjoern-janson/" + quote(name)
    with urlopen(url, timeout=30) as response:
        return response.read().decode("utf-8")


def verify(row, lines, formula=None):
    a, b = row["start"], row["end"]
    if not 1 <= a <= b <= len(lines):
        raise ValueError("invalid line range")
    text = "\n".join(lines[a-1:b])
    if "excerpt" in row:
        if text != row["excerpt"]:
            raise ValueError("excerpt mismatch")
    elif hashlib.sha256(text.encode()).hexdigest() != row["sha256"]:
        raise ValueError("passage digest mismatch")
    if formula is not None and json.loads(text.removesuffix(",")) != formula:
        raise ValueError("published formula differs from current entry")


def audit(fetch):
    groups = {}
    catalog = read("catalog/results.json")
    formulas = read("formulas/entries.json")
    provenance = read("formulas/provenance.json")
    if [r["id"] for r in provenance] != [f["id"] for f in formulas]:
        raise ValueError("formula ID mismatch")
    for row in catalog:
        groups.setdefault(key(row), []).append((row["id"], row, None))
    for row, formula in zip(provenance, formulas):
        pin = row["publication"]
        groups.setdefault(key(pin), []).append((row["id"], pin, formula))
        for ref in row["comparisons"]:
            groups.setdefault(key(ref), []).append((row["id"], ref, None))

    checked = failed = unavailable = 0
    for name, items in groups.items():
        try:
            lines = fetch(name).splitlines()
        except (OSError, UnicodeError) as error:
            print(f"UNAVAILABLE {name} ({len(items)} references): {error}")
            unavailable += len(items)
            continue
        for label, row, formula in items:
            try:
                verify(row, lines, formula)
            except ValueError as error:
                print(f"FAIL {label} {name} lines {row['start']}-{row['end']}: {error}")
                failed += 1
            else:
                checked += 1
    print(f"{len(groups)} files, {checked} verified, {failed} failed, "
          f"{unavailable} unavailable")
    return int(bool(failed or unavailable))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mirror", type=Path, help="directory containing repo/commit/path")
    args = parser.parse_args()
    if args.mirror:
        raise SystemExit(audit(lambda name: (args.mirror / name).read_text(encoding="utf-8")))
    raise SystemExit(audit(download))
