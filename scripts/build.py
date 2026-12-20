"""Check data/institutions/*.json, build data/all.json and docs/social-activity.md.

python scripts/build.py          check, then write data/all.json and docs/social-activity.md
python scripts/build.py --check  check only (fails if a built file is out of date)
"""
import calendar, json, re, sys
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
REPORT = ROOT / "docs" / "social-activity.md"
cfg = json.loads((DATA / "categories.json").read_text(encoding="utf-8"))
REQUIRED = {"code", "name", "category", "parent", "status", "activity", "monitor",
            "website", "socials", "verified", "last_update"}
NETWORKS = {"linkedin", "x", "facebook", "instagram"}
LAST_POST = re.compile(r"\d{4}-\d{2}(-\d{2})?|no posts")
DAY = re.compile(r"\d{4}-\d{2}-\d{2}")
errors, rows = [], []


def earliest_day(value):
    """'2026-03-14' -> that day; '2026-03' -> 1 March."""
    y, m, *d = (int(p) for p in value.split("-"))
    return date(y, m, d[0] if d else 1)


def latest_day(value):
    """'2026-03-14' -> that day; '2026-03' -> 31 March (the latest it can be)."""
    y, m, *d = (int(p) for p in value.split("-"))
    return date(y, m, d[0] if d else calendar.monthrange(y, m)[1])


def check_activity(who, network, page):
    """last_post and last_post_checked are optional on every page, but go together."""
    post, checked = page.get("last_post"), page.get("last_post_checked")
    if post is None and checked is None:
        return
    if post is None or checked is None:
        errors.append(f"{who}: {network} needs both last_post and last_post_checked")
        return
    if not isinstance(post, str) or not LAST_POST.fullmatch(post):
        errors.append(f"{who}: {network} last_post '{post}' must be YYYY-MM-DD, YYYY-MM or 'no posts'")
        return
    if not isinstance(checked, str) or not DAY.fullmatch(checked):
        errors.append(f"{who}: {network} last_post_checked '{checked}' must be YYYY-MM-DD")
        return
    try:
        if post != "no posts" and earliest_day(post) > date.fromisoformat(checked):
            errors.append(f"{who}: {network} last_post {post} is after last_post_checked {checked}")
    except ValueError as e:
        errors.append(f"{who}: {network} bad date ({e})")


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
        for network, page in r["socials"].items():
            if page:
                check_activity(who, network, page)
        rows.append({"code": r["code"], "name": r["name"], "group": group, **r})

codes = Counter(r["code"] for r in rows)
pages = Counter(r["socials"]["linkedin"]["url"].lower() for r in rows if r["socials"].get("linkedin"))
errors += [f"code {c} is used {n} times" for c, n in codes.items() if n > 1]
errors += [f"LinkedIn page {u} is used {n} times" for u, n in pages.items() if n > 1]
errors += [f"{r['code']}: parent '{r['parent']}' does not exist" for r in rows if r["parent"] and r["parent"] not in codes]

if errors:
    print("\n".join(errors))
    sys.exit(1)


# ---------- Social activity report: docs/social-activity.md ----------

QUIET_MONTHS = cfg["social_quiet_months"]
REPORT_NETWORKS = [("linkedin", "LinkedIn"), ("facebook", "Facebook"), ("instagram", "Instagram"), ("x", "X")]


def months_before(day, months):
    """The same day `months` months earlier (clamped to the end of a short month)."""
    y, m = divmod(day.year * 12 + day.month - 1 - months, 12)
    m += 1
    return date(y, m, min(day.day, calendar.monthrange(y, m)[1]))


def page_state(page):
    """Return (state, cell text) for one social page: none, not_checked, quiet or active."""
    if not page:
        return "none", "–"
    if "last_post" not in page:
        return "not_checked", f"[not checked]({page['url']})"
    post, checked = page["last_post"], page["last_post_checked"]
    if post == "no posts" or latest_day(post) <= months_before(date.fromisoformat(checked), QUIET_MONTHS):
        return "quiet", f"**[{post}]({page['url']})** quiet"
    return "active", f"[{post}]({page['url']})"


def cell(value):
    return value.replace("|", "\\|")


monitored = sorted((r for r in rows if r["monitor"] != "off"), key=lambda r: (r["group"], r["name"].lower()))
states, quiet, table = Counter(), [], []
for r in monitored:
    cells = []
    for network, title in REPORT_NETWORKS:
        page = r["socials"].get(network)
        state, value = page_state(page)
        states[state] += 1
        cells.append(value)
        if state == "quiet":
            quiet.append(f"| {cell(r['name'])} | `{r['code']}` | {r['group']} | [{title}]({page['url']}) "
                         f"| {page['last_post']} | {page['last_post_checked']} |")
    table.append(f"| {cell(r['name'])} | `{r['code']}` | {r['group']} | {r['monitor']} | " + " | ".join(cells) + " |")

off = sum(r["monitor"] == "off" for r in rows)
lines = [
    "# Social media activity",
    "",
    "Built by `python scripts/build.py` from `data/institutions/`. Do not edit by hand.",
    "",
    f"Latest post on each social page of the {len(monitored)} institutions with `monitor` set to "
    f"`high` or `normal`. The {off} institutions with `monitor: off` are left out.",
    "",
    f"A page is **quiet** when its latest post is {QUIET_MONTHS} months or more older than the day it was "
    f"checked, or when it has no posts. Change the limit with `social_quiet_months` in "
    f"`data/categories.json`. A month-only date counts as the last day of that month.",
    "",
    "| Pages | Count |",
    "|---|---|",
    f"| Active | {states['active']} |",
    f"| Quiet | {states['quiet']} |",
    f"| Not checked yet | {states['not_checked']} |",
    f"| No page in the data | {states['none']} |",
    "",
    f"## Quiet pages ({len(quiet)})",
    "",
]
if quiet:
    lines += ["| Institution | Code | Group | Page | Last post | Checked |", "|---|---|---|---|---|---|", *quiet]
else:
    lines.append("None.")
lines += [
    "",
    "## All monitored institutions",
    "",
    "Each cell is the date of the latest post, linked to the page. `not checked` means the page has no "
    "`last_post` yet, and `–` means the data has no page for that network.",
    "",
    "| Institution | Code | Group | Monitor | " + " | ".join(t for _, t in REPORT_NETWORKS) + " |",
    "|---|---|---|---|" + "---|" * len(REPORT_NETWORKS),
    *table,
]
report = "\n".join(lines) + "\n"

text = json.dumps(rows, ensure_ascii=False, indent=2) + "\n"
target = DATA / "all.json"
if "--check" in sys.argv:
    stale = [str(p.relative_to(ROOT)) for p, t in ((target, text), (REPORT, report))
             if not p.exists() or p.read_text(encoding="utf-8") != t]
    if stale:
        sys.exit(f"{' and '.join(stale)} out of date: run python scripts/build.py")
else:
    target.write_text(text, encoding="utf-8", newline="\n")
    REPORT.write_text(report, encoding="utf-8", newline="\n")
print(f"OK: {len(rows)} institutions, {len(monitored)} in the social activity report")
