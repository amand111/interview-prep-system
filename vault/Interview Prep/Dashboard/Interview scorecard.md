# Interview scorecard

How every real round is judged: the way an interviewer would file it, with a **verdict** and **written feedback**. No /10 scores and no pass percentages.

## ✍️ In points

- **Two parts per round:** one verdict on the whole round + a rating for each skill

- **The core skill of the round decides the verdict.** A great intro can't rescue a design round

- **The result never changes the verdict.** Judge what happened in the round; the result sits next to it

- **Judged at that company's own bar** and level

- **The feedback is a prediction** from the recording or notes. Real feedback, when you get it, is worth more

## The verdict: 6 steps, no neutral

| Verdict | What the interviewer is saying |
|---|---|
| **Strong Hire** | Clearly above the bar. "I'd argue for this person" |
| **Hire** | Meets the bar. Small gaps, nothing worrying |
| **Lean Hire** | Just over the bar. Real doubts, but I'd see them again |
| **Lean No Hire** | Just under the bar. Good signs, but the core skill wasn't shown |
| **No Hire** | Below the bar on the core skill |
| **Strong No Hire** | Far below, or a serious concern (dishonest, rude) |

- **For a recruiter screen,** read Hire as "send to the next round"

## Each skill: 4 ratings

- **Strong** · clearly above the bar, unprompted

- **Good** · did it well with little or no help

- **Mixed** · partly right, or needed help to get there

- **Weak** · wrong, missing, or not explained

- **Not rated** · not asked, or not fair to judge

## How ratings become a verdict

```mermaid
flowchart LR
    A[Core skill of the round] --> B{How did it go?}
    B -- Strong or Good --> C[Hire side]
    B -- Mixed --> D{Needed many hints?<br/>Main part finished?}
    B -- Weak --> E[No Hire side]
    D -- few hints, finished --> C
    D -- many hints, unfinished --> F[Lean, either way]
    C --> G[Other skills move it<br/>one step up or down]
    E --> G
    F --> G
```

- **Core skill by round:** coding = working solution · design = answers the question asked · deep dive = I can defend my own work · hiring manager = depth + fit · recruiter = fit, clarity, logistics

## Every round so far

Give each verdict **before** the result comes in. Then the table shows how reliable the verdicts are. A second reviewer (another AI, or a friend) scores separately and never copies the first.

| Round | Reviewer 1 | Reviewer 2 | Result |
|---|---|---|---|
| [[Acme AI]] R1 coding, 18 Dec *(example)* | **Lean Hire** |  | ✅ moved on |

## Real feedback received

| Round | What they said |
|---|---|
|  |  |

## What keeps coming back

**Pros**

- 

**Cons**

- 

**If I fix one thing:** 

> [!note]- Where this scale comes from
> - Six steps: the scale described for [Google by Exponent](https://www.tryexponent.com/blog/google-coding-interview-rubric), a third-party page
> - No neutral: [Lever](https://www.lever.co/?p=51128) and [Greenhouse](https://support.greenhouse.io/hc/en-us/articles/15756249510427-Scorecards-FAQ) use similar scales
> - The wording and the "how ratings become a verdict" rule are the author's own
