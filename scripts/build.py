"""Check data/institutions/*.json and data/careers/*.json, build data/all.json,
docs/social-activity.md and docs/careers.md.

python scripts/build.py          check, then write the built files
python scripts/build.py --check  check only (fails if a built file is out of date)
"""
import calendar, json, re, sys
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
REPORT = ROOT / "docs" / "social-activity.md"
CAREERS_REPORT = ROOT / "docs" / "careers.md"
cfg = json.loads((DATA / "categories.json").read_text(encoding="utf-8"))
REQUIRED = {"code", "name", "category", "parent", "status", "activity", "monitor",
            "website", "socials", "verified", "last_update"}
NETWORKS = {"linkedin", "x", "facebook", "instagram"}
LAST_POST = re.compile(r"\d{4}-\d{2}(-\d{2})?|no posts")
CAREERS_LAST_POST = re.compile(r"\d{4}-\d{2}(-\d{2})?|no posts|undated")
CAREERS_REQUIRED = {"code", "name", "careers", "linkedin_jobs", "note", "last_update"}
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


def check_activity(who, network, page, pattern=LAST_POST, allowed="YYYY-MM-DD, YYYY-MM or 'no posts'"):
    """last_post and last_post_checked are optional on every page, but go together."""
    post, checked = page.get("last_post"), page.get("last_post_checked")
    if post is None and checked is None:
        return
    if post is None or checked is None:
        errors.append(f"{who}: {network} needs both last_post and last_post_checked")
        return
    if not isinstance(post, str) or not pattern.fullmatch(post):
        errors.append(f"{who}: {network} last_post '{post}' must be {allowed}")
        return
    if not isinstance(checked, str) or not DAY.fullmatch(checked):
        errors.append(f"{who}: {network} last_post_checked '{checked}' must be YYYY-MM-DD")
        return
    try:
        if post not in ("no posts", "undated") and earliest_day(post) > date.fromisoformat(checked):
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

# ---------- Careers pages: data/careers/<group>.json ----------

by_code = {r["code"]: r for r in rows}
careers = []
for group in cfg["groups"]:
    path = DATA / "careers" / f"{group}.json"
    if not path.exists():
        errors.append(f"data/careers/{group}.json is missing (use [] when the group has no careers page yet)")
        continue
    for c in json.loads(path.read_text(encoding="utf-8")):
        who = f"careers/{group}.json / {c.get('code')} {c.get('name')}"
        missing = CAREERS_REQUIRED - c.keys()
        if missing:
            errors.append(f"{who}: missing {sorted(missing)}")
            continue
        inst = by_code.get(c["code"])
        if not inst:
            errors.append(f"{who}: code does not exist in data/institutions/")
            continue
        if inst["group"] != group:
            errors.append(f"{who}: institution is in {inst['group']}.json, so its careers page goes in careers/{inst['group']}.json")
        if c["name"] != inst["name"]:
            errors.append(f"{who}: name must be '{inst['name']}', as in data/institutions/")
        if c["careers"] is None and c["linkedin_jobs"] is None:
            errors.append(f"{who}: needs careers, linkedin_jobs or both")
        li = inst["socials"].get("linkedin")
        if c["linkedin_jobs"] is not None and not li:
            errors.append(f"{who}: linkedin_jobs needs a LinkedIn page in data/institutions/")
        elif c["linkedin_jobs"] is not None and c["linkedin_jobs"].get("url") != li["url"].rstrip("/") + "/jobs/":
            errors.append(f"{who}: linkedin_jobs url must be {li['url'].rstrip('/')}/jobs/, the LinkedIn page plus /jobs/")
        elif c["linkedin_jobs"] is not None and c["linkedin_jobs"].get("verified") != li["verified"]:
            errors.append(f"{who}: linkedin_jobs verified must be {str(li['verified']).lower()}, as on the LinkedIn page")
        for source in ("careers", "linkedin_jobs"):
            page = c[source]
            if page is None:
                continue
            if not isinstance(page, dict) or not re.match(r"https?://\S+$", page.get("url", "")):
                errors.append(f"{who}: {source} needs a url")
                continue
            if not isinstance(page.get("verified"), bool):
                errors.append(f"{who}: {source} verified must be true or false")
            if page.get("offers_url") and not re.match(r"https?://\S+$", page["offers_url"]):
                errors.append(f"{who}: bad offers_url {page['offers_url']}")
            check_activity(who, source, page, CAREERS_LAST_POST, "YYYY-MM-DD, YYYY-MM, 'no posts' or 'undated'")
            offers = page.get("open_offers")
            if offers is not None and (not isinstance(offers, int) or isinstance(offers, bool) or offers < 0):
                errors.append(f"{who}: {source} open_offers must be a whole number or null")
            if offers is not None and "last_post_checked" not in page:
                errors.append(f"{who}: {source} open_offers needs last_post and last_post_checked")
        if not DAY.fullmatch(str(c["last_update"])):
            errors.append(f"{who}: last_update must be YYYY-MM-DD")
        careers.append({"group": group, **c})

career_codes = Counter(c["code"] for c in careers)
errors += [f"careers: code {c} is used {n} times" for c, n in career_codes.items() if n > 1]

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



# ---------- Careers report: docs/careers.md ----------

def careers_cell(page):
    if not page:
        return "–", "–"
    if "last_post" not in page:
        return "not checked", "–"
    offers = "?" if page.get("open_offers") is None else str(page["open_offers"])
    return page["last_post"], offers


group_names = list(cfg["groups"])
careers.sort(key=lambda c: (group_names.index(c["group"]), c["name"].lower()))
counts = Counter(c["group"] for c in careers if c["careers"])
li_counts = Counter(c["group"] for c in careers if c["linkedin_jobs"])
unverified = [c for c in careers if c["careers"] and not c["careers"]["verified"]]
clines = [
    "# Careers pages",
    "",
    "Built by `python scripts/build.py` from `data/careers/`. Do not edit by hand.",
    "",
    f"Job sources of {len(careers)} institutions: the careers (recruitment) page on their own site, and "
    "the Jobs tab of their LinkedIn page (the LinkedIn page plus `/jobs/`). Each shows the latest job offer "
    "seen on the day it was checked. `undated` means offers are listed without a publication date, and "
    "`not checked` means the offers have not been looked at yet.",
    "",
    "| Group | Careers pages | LinkedIn jobs |",
    "|---|---|---|",
    *[f"| {g} | {counts[g]} | {li_counts[g]} |" for g in group_names],
    f"| **Total** | {sum(counts.values())} | {sum(li_counts.values())} |",
    "",
    f"## Careers pages not verified ({len(unverified)})",
    "",
]
if unverified:
    clines += ["| Institution | Code | Group | Page | Note |", "|---|---|---|---|---|"]
    clines += [f"| {cell(c['name'])} | `{c['code']}` | {c['group']} | [careers]({c['careers']['url']}) "
               f"| {cell(c['note'] or '')} |" for c in unverified]
else:
    clines.append("None.")
clines += [
    "",
    "## All job sources",
    "",
    "A LinkedIn jobs link marked *not verified* comes from a LinkedIn page that is not verified yet.",
    "",
    "| Institution | Code | Group | Careers page | Offers page | Latest offer | Open offers | Checked "
    "| LinkedIn jobs | LinkedIn latest | Note |",
    "|---|---|---|---|---|---|---|---|---|---|---|",
]


def link(page, label):
    if not page:
        return "–"
    return f"[{label}]({page['url']})" + ("" if page["verified"] else " (not verified)")


for c in careers:
    page, lj = c["careers"], c["linkedin_jobs"]
    latest, offers = careers_cell(page)
    li_latest, _ = careers_cell(lj)
    offers_link = f"[offers]({page['offers_url']})" if page and page.get("offers_url") else "–"
    checked = page.get("last_post_checked", "–") if page else "–"
    clines.append(f"| {cell(c['name'])} | `{c['code']}` | {c['group']} | {link(page, 'careers')} "
                  f"| {offers_link} | {latest} | {offers} | {checked} | {link(lj, 'jobs')} | {li_latest} "
                  f"| {cell(c['note'] or '')} |")
careers_report = "\n".join(clines) + "\n"

text = json.dumps(rows, ensure_ascii=False, indent=2) + "\n"
target = DATA / "all.json"
built = ((target, text), (REPORT, report), (CAREERS_REPORT, careers_report))
if "--check" in sys.argv:
    stale = [str(p.relative_to(ROOT)) for p, t in built if not p.exists() or p.read_text(encoding="utf-8") != t]
    if stale:
        sys.exit(f"{' and '.join(stale)} out of date: run python scripts/build.py")
else:
    for p, t in built:
        p.write_text(t, encoding="utf-8", newline="\n")
print(f"OK: {len(rows)} institutions, {len(monitored)} in the social activity report, "
      f"{sum(counts.values())} careers pages, {sum(li_counts.values())} LinkedIn jobs pages")
