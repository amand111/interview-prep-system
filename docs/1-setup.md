# 1. Setup

Steps 1–4 give you the full system by hand. Steps 5–7 are optional.

## Step 1: Get your own private copy

Your copy will hold salaries, recruiter names and debriefs, so **keep it private**.

1. On GitHub, choose **Use this template** → **Create a new repository** → **Private**. If the button isn't there, download the ZIP and make a new private repo from it. Don't fork: a fork of a public repo is public.

2. Clone your copy.

**Already have a vault?** Copy `vault/Interview Prep` and `vault/templates` into its top level. The dashboards use the path `Interview Prep/…`, so keep that name.

## Step 2: Open it in Obsidian

1. Install [Obsidian](https://obsidian.md) **1.10 or later**. The dashboards use the built-in **Bases** feature.

2. **Open folder as vault** → choose the **`vault`** folder, not the repo folder.

3. In **Settings → Core plugins**, check that **Bases** is on.

4. Open `Interview Prep/Dashboard/Job Board`. You should see **Acme AI** in Pipeline and **Globex** in Applied. "Next 7 days" stays empty unless a `due` date is near.

## Step 3: Install two community plugins

| Plugin | Why | Setting |
|---|---|---|
| **Templater** | asks a few questions, then creates the company or person note in the right folder | Template folder location: `templates` |
| **Excalidraw** | system design canvases | none |

## Step 4: Make it yours

- [ ] **Prep:** your goal and 3 focus areas

- [ ] **Targets:** your two-week plan

- [ ] **Target List:** your floor, your target, what you won't consider

- [ ] **Stories:** your intro and first 3 stories

- [ ] **First real company:** command palette → **Templater: Create new note from template** → `Job Hunt/Company`

- [ ] **Delete the examples:** search `tag:#example`, then delete the `Acme AI`, `Globex` and `Parking Lot (example)` folders, the 3 people and the agency. Also remove the example rows in Log, Interview scorecard and Lessons from rounds

## Step 5 (optional): Claude

1. Install [Claude Code](https://code.claude.com/docs), and start it in the `vault` folder.

2. Fill in **About me** in `vault/CLAUDE.md`. Claude reads that file by itself.

3. Try: *"Recruiter from Initech emailed me about a backend role, call on Friday 4 pm. Add it."*

More in [3. Working with Claude](3-claude.md).

## Step 6 (optional): Role watchlist

Needs only Python 3. Edit the rules in `Job Hunt/Watchlist/Watchlist.md`, then run this from the `vault` folder:

```bash
python3 "Interview Prep/Job Hunt/Watchlist/watch.py"
```

It supports companies that use **Greenhouse** or **Ashby** job boards.

## Step 7 (optional, macOS): Record and transcribe rounds

Install [call-recorder](https://github.com/amand111/call-recorder). To save into this vault, set `INTERVIEW_REC_ROOT` to the full path of `vault/Interview Prep/Recordings`.

**Ask before recording the other person.** In many places it's illegal without their agreement. The default records only your own mic.

## If something looks wrong

| Problem | Check |
|---|---|
| Company missing from the board | Is `type: company` there? Is the YAML valid? Quote text that contains `: ` or starts with `[[` |
| All tables empty | Did you open the `vault` folder? Is `Interview Prep` at its top level? |
| `<% … %>` text inside a note | It was made with the core Templates plugin. Use Templater |
| Link in a table isn't clickable | The whole value must be a link: `"[[Name]]"` |
