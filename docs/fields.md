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
| `socials` | `linkedin`, `x`, `facebook`, `instagram`: each `{url, verified}` or `null` |
| `verified` | `true` only when every link of the institution is verified |
| `last_update` | Last change, `YYYY-MM-DD` |

`group` is not written in the institution files: it is the file name, and the script adds it to `all.json`.

LinkedIn can also have `last_post` (a date, a month, or `no posts`), `last_post_checked`, and `other_pages` (extra pages of the same institution).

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
