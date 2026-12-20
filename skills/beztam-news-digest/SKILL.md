---
name: "beztam-news-digest"
description: "Build the BeztamDigest weekly news digest for Moroccan banks and fintechs from official websites, Google News and Google Search (no LinkedIn). Use when asked for the bank/fintech digest or recent news."
---

# BeztamDigest news digest

You (Claude) do the work yourself with web search and web fetch. No scripts, no browser login, and never LinkedIn or other social networks.

## Inputs
- Organization list: `data/all.json` in the `maroc-finance-data` repo (local folder `Beztam\maroc-finance-data`, or a clone of the GitHub repo), or the file the user names. For each organization take `name`, `code`, `group`, `category`, `monitor` and `website.url`. By default keep only `monitor = high`; add `normal` if the user asks for everything; skip `off`.
- Options the user may give: `days` (default 7), `group` (e.g. banks, payments, fintechs), `category` (e.g. participatory_bank), `only` (a name or code), `limit` (first N).
- If no list is available, use the 5 Moroccan banks (Attijariwafa bank, BMCE/Bank of Africa, Banque Populaire/BCP, CIH Bank, Al Barid Bank) and ask before going further.

## Sources, in this order, for each organization
1. **Official website**: find the official domain (from the JSON, or by searching `"<name>" site officiel`). Fetch its news, press, "actualités", "communiqués" or investor-relations page and read the newest items with their dates.
2. **Google News**: fetch `https://news.google.com/rss/search?q=%22<name>%22+when:<days>d&hl=fr&gl=MA&ceid=MA:fr`, and the same with `hl=en&gl=MA&ceid=MA:en`. Parse each `<item>`: title, link, pubDate, source.
3. **Google Search**: web search for `"<name>" Maroc` and `"<name>" actualité` limited to the window, to catch what 1 and 2 missed.

If a source fails or is blocked, note it in `error` and go on. Do not try to get around blocks, CAPTCHAs or paywalls.

## Rules
- Keep only items dated within the last `days` days from today. Items with no date: keep only from the official site, and mark `approx_date` empty with `status = undated`.
- The item must be about the organization itself (not a homonym, not a passing mention in a list). When unsure, leave it out.
- Remove duplicates: the same story from several outlets is one row; keep the official source first, otherwise the earliest outlet, and list the others in `other_sources`.
- Never invent a date, link or quote. Every row has a real URL you opened or got from the feed.
- Go in batches (about 10 organizations) and save the files after each batch so a stop keeps partial results.

## Output
Write to `output/` (create it): `recent_news.csv` (UTF-8 with BOM), `recent_news.json`, `recent_news.md`.

Columns, one row per item: `org_name, org_code, org_category, official_site, status, source_type (official|google_news|google_search), source_name, title, summary, date, approx_date, url, other_sources, scraped_at, error`.

When the `maroc-finance-data` repo is available, also:
- add each dated item to `posts/YYYY-MM/website.json` (month of the item), in the post format of `docs/fields.md`, with `source = website`. Read the file first and never add an `id` that is already there;
- save the Markdown summary as `digests/YYYY-MM-DD.md`.
Do not commit or push unless the user asks.

An organization with nothing in the window gets one row with `status = no_recent_news` (or `error`).

`recent_news.md`: a title with the date range, then organizations grouped by category, most active first, each item as `- YYYY-MM-DD [title](url) (source): one-line summary`, then a "No recent news" section listing the rest.

## Finish
Tell the user in a few lines: how many organizations were checked, how many had news, the 3 to 5 most notable items with links, and any errors. Attach the three files.