# 2. How it works

## The one idea

**Each company is one note, and its status lives in that note's properties.** Every table is a live view of those properties, so you update one place.

```mermaid
flowchart LR
  E["Email, calls,<br/>calendar"] --> C["Company note<br/>properties + prep + debriefs"]
  P["Person notes"] --> B
  C --> B["Job Board.base<br/>all views"]
  B --> J["Job Board"]
  B --> N["Prep: next 7 days"]
  C --> T["Targets: live counts"]
  C --> S["Scorecard + Lessons"]
  S --> N
```

## Where things go

```
Interview Prep/
├── Dashboard/                    what you look at
│   ├── Job Board                 pipeline, applied, referrals, pay, contacts, lost
│   ├── Targets                   two-week plan + live counts
│   └── Interview scorecard       how rounds are judged, every verdict
├── Planning & Accountability/
│   ├── Prep                      start here every day
│   ├── Lessons from rounds       habits being fixed
│   ├── Log                       one line per day
│   └── Job Board.base            the views themselves
├── Job Hunt/
│   ├── Companies/<Company>/      one note + its JDs, PDFs, take-homes
│   ├── People/ · Agencies/       recruiters, interviewers, referrers
│   ├── Target List/ · Watchlist/ who to apply to, live role alerts
│   └── Resume/
├── Study/
│   ├── System Design/Mocks/      one folder per attempt: canvas + review
│   ├── LLD/                      one folder per problem: note + code
│   └── Behavioral/Stories        intro, STAR stories, rehearsal tracker
└── Recordings/                   audio and transcripts, never pushed
```

## Stages

| Stage | Means |
|---|---|
| **Target** | want to work there, nothing done |
| **To apply** | role found, application not sent |
| **Applied** | sent, no contact yet. **Not** in the pipeline |
| **Agency** | a third-party recruiter is involved, the company isn't yet |
| **HR Screen** | the company's recruiter asked for a call |
| **Technical Screen → Assignment → Tech Interviews** | in the process; name the round in `next_step` |
| **Offer** | |
| **Rejected / Withdrawn / On hold** | for a lost role, fill `lost_at`, `lost_on`, `lost_reason`, `lesson` |

## The properties that matter

| Property | Example | Used for |
|---|---|---|
| `tier` | `A2` | sorting, referrals view |
| `stage`, `stage_status` | `Tech Interviews`, `scheduled` | which table it's in |
| `next_step`, `due` | `R2 system design`, `2027-01-05` | Next 7 days |
| `last_update` | `2026-12-22` | "Days quiet" |
| `via` | `"[[Jordan Example]]"` | who brought it |
| `screens_done`, `tech_rounds_done` | `1` | live counts in Targets |
| `referrer`, `referral_status` | `"[[Riley Referrer]]"`, `Asked` | Referrals view |
| `comp_mid`, `comp_senior`, `wlb`, `floor` | free text | Comp view |

## The routine

**When something happens** (2 min)

- Update the company's `stage`, `next_step`, `due` and `last_update`

- Add a Timeline line, and a line in Log if it's a real change

**Daily** (10 min): open **Prep** → next rounds → follow up on anything quiet for 5+ days (10+ for Applied)

**Before a round**

1. Fill in **Role prep**: format, likely topics, stories, questions to ask

2. Refresh **Why join us?** with the job description

3. Just before the call, read only **3 strengths and 3 reminders**

**After a round** (same day)

1. Insert the **Round Debrief** template into the company note

2. Rate each skill with evidence, then give the verdict, **before** you know the result

3. Write **at most 3 fixes**

4. Update **Habits I'm fixing**, and add 1 to `screens_done` or `tech_rounds_done`

**Sunday** (30 min): check conversion rates in Targets → choose the next two weeks → commit your private repo

## Practice

- **System design:** create a timed canvas, draw on it, then review it with the Design Mock Review template. From the `vault` folder:

```bash
python3 "Interview Prep/Study/System Design/Mocks/tools/new_mock.py" "Bitly" "Design a URL shortener"
```

- **LLD:** one folder per problem with the LLD Problem template and your code

- **Stories:** read the points → close the page → say it aloud in 90 s → compare

## Why it's built this way

- **Targets cover only what you control.** Timed runs and follow-ups are targets. Replies and offers are counted, not judged

- **Verdicts, not /10.** Interviewers file hire or no-hire, so the debrief does too

- **The result never rewrites the verdict.** Otherwise you can't tell whether your self-assessment is any good

- **A mistake needs a repeat to become a habit.** Once is a lesson; twice gets a drill; two clean real rounds and it's gone

- **At most 3 fixes, and 3 reminders before a call.** Longer lists don't get used
