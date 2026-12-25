# Interview Prep System

An [Obsidian](https://obsidian.md) vault that runs a job search from one place: **application tracking, interview prep, mocks, debriefs and lessons**. Claude can keep it updated, but that's optional.

Everything in it is a blank template or a fictional example.

```mermaid
flowchart LR
  A["Find roles<br/>Target List · Watchlist"] --> B["Track<br/>Job Board"]
  B --> C["Prepare<br/>Role prep · Stories · Mocks"]
  C --> D["Interview"]
  D --> E["Debrief<br/>Verdict + 3 fixes"]
  E --> F["Lessons<br/>Habits I'm fixing"]
  F --> C
  E --> B
```

## What you get

- **Job Board:** pipeline, waiting applications, referrals, pay, contacts and lost roles, all live from one note per company

- **Prep page:** next rounds, 3 focus areas, a two-week checklist

- **Targets:** a plan for what you control, with counts that update themselves

- **Interview scorecard:** hire / no-hire verdicts and predicted feedback, not /10 scores

- **Mock tools:** a script that creates timed system design canvases

- **Role watchlist:** a script that checks company job boards for the roles you want

- **Claude setup:** working rules, plus a twice-daily email and calendar sync prompt

## Quick start

1. Make your own **private** copy of this repo and clone it

2. In Obsidian: **Open folder as vault** → choose the **`vault`** folder

3. Install the **Templater** and **Excalidraw** plugins, and set Templater's template folder to `templates`

4. Open `Interview Prep/Dashboard/Job Board`, look at the two example companies, then add your own

**Already have a vault?** [Add it to your existing vault](docs/1-setup.md#add-it-to-your-existing-vault) without overwriting your files.

## Guide

1. [Setup](docs/1-setup.md): every step, including the optional ones

2. [How it works](docs/2-how-it-works.md): folders, stages, properties, daily routine

3. [Working with Claude](docs/3-claude.md): what to say, automatic sync, limits

## Privacy

Your filled-in copy will hold salaries, recruiter contacts and interview details. **Keep it in a private repo.** Recordings and transcripts are git-ignored.

## License

[MIT](LICENSE)
