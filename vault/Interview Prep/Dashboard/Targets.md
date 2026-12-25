---
cssclasses: wide
leetcode_75: 0
timed_mediums: 0
stories_rehearsed: 0
updated:
---
# Targets

**Goal:** *how many offers, by when, and the floor you'd accept*

## Next two weeks: only what I control

| What | Two-week target | Why this one |
|---|---|---|
| **Timed design runs** | 3 |  |
| **Timed mediums** | 4, code running by min 20 |  |
| **Timed LLD problems** | 2, entities as code by min 15 |  |
| **Stories aloud** | 4, 90 s each |  |
| **Follow-ups and asks** |  |  |
| **Days off** | at least 2, planned | rest is part of the plan |

- **Not targets:** replies, passes, offers. They depend on other people too, so they're counted below but not judged

- **If a week goes badly:** one timed run and one follow-up still counts

- **Next check:** *date*

## Scoreboard

Everything here is counted by Bases from your notes. The **Sum / Filled** line at the bottom of each table is the running total.

**Now: pipeline**

```base
filters:
  and:
    - file.inFolder("Interview Prep/Job Hunt/Companies")
    - type == "company"
formulas:
  started: 'if(stage && stage != "Target" && stage != "Applied" && !(lost_at && lost_at.startsWith("Applied")), 1, 0)'
  applied: 'if(stage == "Applied", 1, 0)'
  active: 'if(stage == "To apply" || stage == "Agency" || stage == "HR Screen" || stage == "Technical Screen" || stage == "Assignment" || stage == "Tech Interviews" || stage == "Offer", 1, 0)'
  screens: 'if(screens_done, screens_done, 0)'
  tech: 'if(tech_rounds_done, tech_rounds_done, 0)'
  in_loop: 'if(stage == "Tech Interviews" || stage == "Offer", 1, 0)'
  offer: 'if(stage == "Offer", 1, 0)'
  ref_asked: 'if(referral_status && !referral_status.startsWith("Not asked") && !referral_status.startsWith("Need"), 1, 0)'
properties:
  file.name:
    displayName: Company
  note.stage:
    displayName: Stage
  formula.started:
    displayName: Processes
  formula.active:
    displayName: Active
  formula.applied:
    displayName: Applied (waiting)
  formula.screens:
    displayName: Screens
  formula.tech:
    displayName: Tech rounds
  formula.in_loop:
    displayName: In loops
  formula.offer:
    displayName: Offers
  formula.ref_asked:
    displayName: Referrals asked
views:
  - type: table
    name: Now - pipeline
    filters:
      or:
        - formula.started == 1
        - formula.applied == 1
        - formula.ref_asked == 1
    order:
      - file.name
      - stage
      - formula.started
      - formula.active
      - formula.applied
      - formula.screens
      - formula.tech
      - formula.in_loop
      - formula.offer
      - formula.ref_asked
    sort:
      - property: formula.tech
        direction: DESC
      - property: formula.screens
        direction: DESC
    summaries:
      formula.started: Sum
      formula.active: Sum
      formula.applied: Sum
      formula.screens: Sum
      formula.tech: Sum
      formula.in_loop: Sum
      formula.offer: Sum
      formula.ref_asked: Sum
```

**Now: mocks** (one row per attempt)

```base
filters:
  or:
    - file.inFolder("Interview Prep/Study/System Design/Mocks")
    - file.inFolder("Interview Prep/Study/LLD")
formulas:
  kind: 'if(file.inFolder("Interview Prep/Study/LLD"), "LLD", "HLD")'
properties:
  file.name:
    displayName: Attempt
  formula.kind:
    displayName: Type
views:
  - type: table
    name: Now - mocks
    filters:
      or:
        - file.name.contains(".excalidraw")
        - type == "lld-mock"
    groupBy:
      property: formula.kind
      direction: ASC
    order:
      - file.name
      - formula.kind
      - file.ctime
    sort:
      - property: file.ctime
        direction: DESC
    summaries:
      file.name: Filled
```

**Now: practice** (edit these numbers in this note's properties)

```base
filters:
  and:
    - file.path == "Interview Prep/Dashboard/Targets.md"
properties:
  note.leetcode_75:
    displayName: LC 75 (of 75)
  note.timed_mediums:
    displayName: Timed mediums
  note.stories_rehearsed:
    displayName: Stories (of 10)
  note.updated:
    displayName: Updated
views:
  - type: table
    name: Now - practice
    order:
      - leetcode_75
      - timed_mediums
      - stories_rehearsed
      - updated
```

> [!note]- What the counts mean
> - **Processes:** companies where HR or a recruiter has made contact. An application with no reply is **Applied (waiting)**, not a process. **Active:** processes still alive. **In loops:** stage Tech Interviews or Offer.
> - **Screens / tech rounds:** add 1 to the company's `screens_done` or `tech_rounds_done` after each round. A take-home counts as a tech round.
> - **HLD mocks** count canvases in `Study/System Design/Mocks/`. **LLD mocks** count notes with `type: lld-mock` in `Study/LLD/`.

> [!note]- Conversion rates (check every Sunday)
> | Stage | Now | Target |
> |---|---|---|
> | Process → tech round |  |  |
> | Tech round → final round |  |  |
> | Final round → offer |  |  |
>
> If a rate is below target two weeks running, that stage gets the next week's prep time.

Related: [[Prep]] · [[Lessons from rounds]] · [[Job Board]] · [[System Design]] · [[Log]]
