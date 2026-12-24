# Fields

## Institution

| Field | Meaning |
|---|---|
| `code` | Unique ID, 3 to 6 capital letters or digits. Never change or reuse it: posts point to it |
| `name` | Usual name |
| `category` | Precise type, see `data/categories.json` |
| `segment` | Fintechs only: what it does. `null` = still to classify |
| `parent` | Code of the parent institution, or `null` |
| `status` | `listed`, or why it is no longer active |
| `activity` | Short description |
| `monitor` | `high`, `normal` or `off`: how closely the skills follow it |
| `website` | `{url, verified}` or `null` |
| `socials` | `linkedin`, `x`, `facebook`, `instagram`: each `{url, verified}` or `null`, plus the optional activity fields below |
| `verified` | `true` only when every link of the institution is verified |
| `last_update` | Last change, `YYYY-MM-DD` |

`group` is not written in the institution files: it is the file name, and the script adds it to `all.json`.

Every social page (LinkedIn, X, Facebook, Instagram) can also have:

| Field | Meaning |
|---|---|
| `last_post` | Date of the latest post: `YYYY-MM-DD`, `YYYY-MM` when only the month is known, or `no posts` |
| `last_post_checked` | Day the page was last looked at, `YYYY-MM-DD` |

The two go together: a page has both or neither. A page with neither shows as *not checked* in [social-activity.md](social-activity.md). Update `last_post_checked` every time the page is checked, even when `last_post` stays the same.

LinkedIn can also have `other_pages` (extra pages of the same institution).

## Social activity report

`python scripts/build.py` also writes [docs/social-activity.md](social-activity.md): the latest post of every social page of the institutions whose `monitor` is not `off`. A page is *quiet* when its latest post is `social_quiet_months` (in `data/categories.json`, 6 by default) or more months older than `last_post_checked`, or when it has `no posts`.

## Careers page

`data/careers/<group>.json` holds the job sources of institutions, one file per group: their careers (recruitment) page and their LinkedIn Jobs tab, with the same group names as `data/institutions/`. An institution goes in the file of its own group. A group with no careers page yet has `[]`.

| Field | Meaning |
|---|---|
| `code` | Institution code, as in `data/institutions/` |
| `name` | Same name as in `data/institutions/` |
| `careers` | The careers page on the institution's own site: `{url, verified}` plus the optional fields below, or `null` |
| `linkedin_jobs` | Second source: the Jobs tab of the institution's LinkedIn page, `{url, verified}` plus the same optional fields, or `null` |
| `note` | Short remark, such as where the offers really are, or `null` |
| `last_update` | Last change, `YYYY-MM-DD` |

An entry needs `careers`, `linkedin_jobs` or both. The `linkedin_jobs` URL is always the LinkedIn page in `data/institutions/` plus `/jobs/`, and its `verified` follows that page: the build fails if the two drift apart, so update both when a LinkedIn page changes.

`careers` and `linkedin_jobs` can also have:

| Field | Meaning |
|---|---|
| `offers_url` | Page that lists the offers, when `url` only links to it |
| `last_post` | Publication date of the latest job offer: `YYYY-MM-DD`, `YYYY-MM`, `no posts` (no offer listed) or `undated` (offers listed without a date) |
| `last_post_checked` | Day the offers were last looked at, `YYYY-MM-DD` |
| `open_offers` | Number of offers listed that day, or `null` |

`last_post` and `last_post_checked` go together, as on social pages. A page with neither shows as *not checked* in [careers.md](careers.md), which `python scripts/build.py` also writes.

## Post

Every skill writes a JSON list to `posts/YYYY-MM/<source>.json`, where the month is that of the post and the source is `website`, `linkedin`, `facebook`, `instagram` or `x`.

| Field | Meaning |
|---|---|
| `id` | The post URL without tracking parameters. A post whose `id` is already in the file is not added again |
| `code` | Institution code |
| `source` | `website`, `linkedin`, `facebook`, `instagram` or `x` |
| `date` | `YYYY-MM-DD` |
| `date_approx` | `true` when the date comes from a relative age such as "2w" |
| `title` | Title, or `null` |
| `summary` | One or two sentences, not the full text |
| `url` | Link to the post |
| `publisher` | Media outlet, or the institution itself |
| `collected_at` | Date of collection |
