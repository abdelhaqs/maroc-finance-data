# maroc-finance-data

Database of banks, fintechs and public institutions in Morocco, with their websites and social media, plus the posts collected from them.

| Folder or file | Content | Edit by hand? |
|---|---|---|
| `data/institutions/` | One file per group of institutions | Yes |
| `data/careers/` | Job sources of each institution (careers page and LinkedIn jobs), one file per group | Yes |
| `data/all.json` | All institutions together, read by the skills | No, built by the script |
| `data/candidates.json` | Names found but not yet reviewed | Yes |
| `data/rejected.json` | Names reviewed and left out, with the reason | Yes |
| `data/categories.json` | Allowed groups, categories, segments and values | Rarely |
| `posts/YYYY-MM/` | Collected posts, one file per source | No, written by the skills |
| `digests/` | Weekly summaries | No, written by the skills |
| `skills/` | Copy of each Claude skill | When a skill changes |
| `docs/fields.md` | Field definitions | When the format changes |
| `docs/social-activity.md` | Latest post on each social page, with quiet pages flagged | No, built by the script |
| `docs/careers.md` | Careers pages and LinkedIn jobs, with their latest job offer | No, built by the script |

## Add or change an institution

1. Edit the right file in `data/institutions/` (or `data/careers/` for a careers page).
2. Run `python scripts/build.py` (Python 3.9+, nothing to install). It checks the data and rebuilds `data/all.json`, `docs/social-activity.md` and `docs/careers.md`.
3. Commit your file and the rebuilt files.

GitHub checks the data on every pull request. After a merge into `main`, the **Update data** workflow rebuilds `data/all.json`, `docs/social-activity.md` and `docs/careers.md` if you forgot step 2, and closes the `needs-verification` issue of every institution now marked `verified: true`.

## Review a candidate

- **Accept:** add it to a file in `data/institutions/` and remove it from `data/candidates.json`.
- **Reject:** move it to `data/rejected.json` with a `reason`.

Field definitions: [docs/fields.md](docs/fields.md)
