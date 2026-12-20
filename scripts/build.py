"""Check data/institutions/*.json and build data/all.json.

python scripts/build.py          check, then write data/all.json
python scripts/build.py --check  check only (fails if all.json is out of date)
"""
import json, re, sys
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
cfg = json.loads((DATA / "categories.json").read_text(encoding="utf-8"))
REQUIRED = {"code", "name", "category", "parent", "status", "activity", "monitor",
            "website", "socials", "verified", "last_update"}
NETWORKS = {"linkedin", "x", "facebook", "instagram"}
errors, rows = [], []

for group, categories in cfg["groups"].items():
    for r in json.loads((DATA / "institutions" / f"{group}.json").read_text(encoding="utf-8")):
        who = f"{group}.json / {r.get('code')} {r.get('name')}"
        missing = REQUIRED - r.keys()
        if missing:
            errors.append(f"{who}: missing {sorted(missing)}")
            continue
        if not re.fullmatch(r"[A-Z0-9]{3,6}", r["code"] or ""):
            errors.append(f"{who}: code must be 3 to 6 capital letters or digits")
        if r["category"] not in categories:
            errors.append(f"{who}: category '{r['category']}' does not belong in this file")
        if r.get("segment") and r["segment"] not in cfg["fintech_segments"]:
            errors.append(f"{who}: unknown segment '{r['segment']}'")
        for key in ("monitor", "status"):
            if r[key] not in cfg[key]:
                errors.append(f"{who}: unknown {key} '{r[key]}'")
        if set(r["socials"]) != NETWORKS:
            errors.append(f"{who}: socials must be exactly {sorted(NETWORKS)}")
        for link in [r["website"], *r["socials"].values()]:
            if link and not re.match(r"https?://\S+$", link.get("url", "")):
                errors.append(f"{who}: bad URL {link.get('url')}")
        rows.append({"code": r["code"], "name": r["name"], "group": group, **r})

codes = Counter(r["code"] for r in rows)
pages = Counter(r["socials"]["linkedin"]["url"].lower() for r in rows if r["socials"].get("linkedin"))
errors += [f"code {c} is used {n} times" for c, n in codes.items() if n > 1]
errors += [f"LinkedIn page {u} is used {n} times" for u, n in pages.items() if n > 1]
errors += [f"{r['code']}: parent '{r['parent']}' does not exist" for r in rows if r["parent"] and r["parent"] not in codes]

if errors:
    print("\n".join(errors))
    sys.exit(1)

text = json.dumps(rows, ensure_ascii=False, indent=2) + "\n"
target = DATA / "all.json"
if "--check" in sys.argv:
    if not target.exists() or target.read_text(encoding="utf-8") != text:
        sys.exit("data/all.json is out of date: run python scripts/build.py")
else:
    target.write_text(text, encoding="utf-8", newline="\n")
print(f"OK: {len(rows)} institutions")
