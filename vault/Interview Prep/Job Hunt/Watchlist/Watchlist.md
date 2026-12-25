---
type: watchlist
tags:
  - job-hunt
---
# Role Watchlist

Board: [[Job Board]] · Companies and pay checks: [[Target List]]

**What this is:** one row per company, with the exact role you want there. `watch.py` (in this folder) checks each company's public job board and rewrites the **Matches** section. Roles first seen in the last 7 days get 🆕.

**Run it** from the vault folder:

```bash
python3 "Interview Prep/Job Hunt/Watchlist/watch.py"
```

**How to edit a rule:**

- **Title has:** at least one of these, as whole words (separate with `/`)

- **Title must not have:** skip the role if the title has any of these

- **Location has:** one of these. Leave empty for any location

- **Board:** `greenhouse` or `ashby`. The slug is the company's name in the job board URL

## Rules

| Company | Board | Slug | Title has | Title must not have | Location has |
|---|---|---|---|---|---|
| Figma | greenhouse | figma | Software Engineer | Manager / Intern | |
| Ramp | ashby | ramp | Software Engineer | Manager / Intern | |

## Matches

<!-- matches:start -->
*Not run yet.*
<!-- matches:end -->
