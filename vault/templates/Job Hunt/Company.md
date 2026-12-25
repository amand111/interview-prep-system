<%*
/* New company note for the Job Board.
   Use: Templater "Create new note from template" -> Job Hunt/Company.
   Asks for name, tier, stage, role, source; creates Companies/<Name>/<Name>.md. */
const name = (await tp.system.prompt("Company name"))?.trim();
if (!name) { new Notice("Company template: cancelled"); return; }
const tiers = ["S+", "S", "A", "A2", "B", "C", "D"];
const tier = await tp.system.suggester(tiers, tiers, false, "Tier");
const stages = ["Target", "To apply", "Applied", "Agency", "HR Screen", "Technical Screen", "Assignment", "Tech Interviews", "Offer"];
const stage = await tp.system.suggester(stages, stages, false, "Stage");
const role = (await tp.system.prompt("Role (blank if unknown)")) || "";
const source = (await tp.system.prompt("Source, e.g. LinkedIn reach-out, Recruiter email, Referral")) || "";
const viaName = ((await tp.system.prompt("Via: person or agency name (blank if none)")) || "").trim();
const today = tp.date.now("YYYY-MM-DD");
const dir = `Interview Prep/Job Hunt/Companies/${name}`;
if (!app.vault.getAbstractFileByPath(dir)) await app.vault.createFolder(dir);
await tp.file.move(`${dir}/${name}`);
const q = (s) => JSON.stringify(s);
-%>
---
type: company
tier: <% tier ?? "" %>
stage: <% stage ?? "Target" %>
stage_status:
role: <% q(role) %>
source: <% q(source) %>
via:
<% viaName ? `  - "[[${viaName}]]"` : "  -" %>
next_step:
due:
first_contact: <% stage && stage !== "Target" ? today : "" %>
last_update: <% today %>
comp:
location:
tags:
  - company
---
# <% name %>

Board: [[Job Board]] · Status, referral and comp are in the properties above. Put JDs, PDFs and take-homes in this folder.

## Overview
*Researched <% tp.date.now("D MMM YYYY") %>. Ratings and pay are self-reported snapshots.*
- **What it does:** 
- **Where:** 
- **Size:** 
- **Stage and funding:** 
- **Revenue and growth:** 
- **Layoffs (last 24 months):** 

**Ratings**

| Source | Overall | Work-life balance | Reviews |
|---|---|---|---|
| Glassdoor |  |  |  |
| AmbitionBox |  |  |  |

**Pay by level** (Levels.fyi, your city and currency, per year)

| Level | Base | Bonus | Stock / yr | Total |
|---|---|---|---|---|
|  |  |  |  |  |

- **What this means for me:** 
- **Sources:** 

## Why join us?
*Skeleton: their product → why it matters to me → what I've done that fits → what I want to grow into. 30–45 s. Refresh with the JD before each round.*

> ""

## Role prep

## People

## Notes
- 

## Conversations
<!-- One entry per call or message: date, who, what was discussed, comp/loop details, follow-ups. -->

## Timeline
- **<% tp.date.now("D MMM") %>:** Added to the board (<% stage ?? "Target" %>).
