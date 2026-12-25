# 3. Working with Claude (optional)

The vault works without it. Claude saves the typing: updating properties, researching companies, writing debriefs, reviewing mocks.

## What to say

| You say | Claude does |
|---|---|
| *"Recruiter from Initech wrote, call Friday 4 pm"* | creates or updates the company and person notes |
| *"Prep me for Acme R2"* | fills in Role prep from the job description and your stories |
| *"Debrief the latest recording"* | writes ratings, verdict and 3 fixes from the transcript |
| *"Start a design mock: rate limiter"* | creates the canvas, reviews each section, asks deep dives |
| *"Draft a reply to this recruiter"* | writes a short draft in chat. **You** send it |

The rules behind this are in [`vault/CLAUDE.md`](../vault/CLAUDE.md). Your writing preferences are in `templates/Writing Style/Writing Style.md`.

## Automatic board sync

The prompt in [`claude/job-board-sync.md`](../claude/job-board-sync.md) checks email and calendar, then updates the notes. The author runs it at 9 am and 6 pm.

1. Connect **Gmail** and **Google Calendar** to Claude.

2. Replace every `{{PLACEHOLDER}}` in the prompt.

3. Run it once by hand in the `vault` folder, and check what it changed.

4. In the Claude desktop app, ask: *"Create a scheduled task from this prompt, every day at 9 am and 6 pm."* These tasks run on your computer.

## Keep these limits

- **Email and calendar stay read-only.** You send every message

- **Only real experience.** Claude uses the numbers and stories you wrote, nothing invented

- **Check sources** for pay, funding and layoffs before you rely on them

- **Interview questions and take-homes may be confidential.** Keep them in your private copy

- Claude sees the notes, transcripts and emails it works on. Leave out anything you don't want processed
