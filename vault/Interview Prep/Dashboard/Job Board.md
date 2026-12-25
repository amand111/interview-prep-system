---
cssclasses: wide
---
# Job Board

> [!info]- How this board works
> Every company is a folder in `Job Hunt/Companies/<Company>/` holding a single note: overview, role prep, people, debriefs, timeline. Its JDs, PDFs and take-homes go in the same folder.
> Status lives in the note's **properties**. The tables below are live views of those properties, so **never edit a table here**: change the company's properties and the board updates itself.
> Stage = where it is; Status = `scheduled` / `done` / `submitted`. `Applied` = no contact from the company yet. A company joins the Pipeline once HR or a recruiter asks for a call.

## Next 7 days

![[Job Board.base#Next 7 days]]

## Pipeline

Only companies where HR or a recruiter has made contact. "Days quiet" over 5 means it needs a follow-up.

![[Job Board.base#Pipeline]]

```mermaid
flowchart LR
  T[Target] --> TA[To apply] --> AP[Applied] --> AG[Agency] --> HR[HR Screen] --> TS[Technical Screen] --> AS[Assignment] --> TI["Tech Interviews<br/>DSA · LLD · HLD · HM"] --> OF[Offer]
  AP -.-> HR
  HR & TS & AS & TI -.-> L["Rejected / Withdrawn"]
```

## Applied, waiting for contact

Over 10 days quiet: follow up once, or ask the referrer to nudge.

![[Job Board.base#Applied, waiting for contact]]

## Referrals (tier S and A)

Give each referrer a role link and a 3-line pitch. Status: Not asked yet → Asked → Referred → Applied.

![[Job Board.base#Referrals]]

## Tiers and compensation

- **S+ / S:** dream companies

- **A:** strong big names

- **A2:** well-funded startups I'd genuinely join

- **B / C:** good companies at or above my floor. Useful for early interviews

- **D:** practice only

- **My floor:** *fill in* · **My target:** *fill in*

- **Apply-now list:** [[Target List]]

![[Job Board.base#Comp]]

## Contacts

![[Job Board.base#Contacts]]

## Lost opportunities

![[Job Board.base#Lost]]

## All companies

![[Job Board.base#All companies]]
