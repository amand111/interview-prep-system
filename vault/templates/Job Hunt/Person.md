<%*
/* New person note (recruiter, HR, interviewer, referrer) for the Job Board's Contacts view.
   Use: Templater "Create new note from template" -> Job Hunt/Person.
   Asks for name, kind, role, companies; creates People/<Name>.md. */
const name = (await tp.system.prompt("Full name"))?.trim();
if (!name) { new Notice("Person template: cancelled"); return; }
const kinds = ["hr", "interviewer", "referrer"];
const kind = await tp.system.suggester(["Recruiter / HR", "Interviewer", "Referrer"], kinds, false, "Who is this?");
const role = (await tp.system.prompt("Role / title, e.g. Senior Technical Recruiter")) || "";
const root = app.vault.getAbstractFileByPath("Interview Prep/Job Hunt/Companies");
const companies = (root?.children ?? []).filter(c => c.children).map(c => c.name).sort();
const picked = [];
while (true) {
  const c = await tp.system.suggester(["✓ Done", ...companies], ["", ...companies], false, picked.length ? `Picked: ${picked.join(", ")}. Add another?` : "Company");
  if (!c) break;
  if (!picked.includes(c)) picked.push(c);
}
const email = (await tp.system.prompt("Email (blank if none)")) || "";
await tp.file.move(`Interview Prep/Job Hunt/People/${name}`);
const q = (s) => JSON.stringify(s);
-%>
---
type: person
companies:
<% picked.map(c => `  - "[[${c}]]"`).join("\n") || "  -" %>
role: <% q(role) %>
email: <% email %>
tags:
  - person
  - <% kind ?? "hr" %>
---
# <% name %>

<% role || "Contact" %> · for <% picked.map(c => `[[${c}]]`).join(", ") || "—" %>

## Notes
- 

## Discussion log
<!-- date, channel, what was said -->

## Timeline
- **<% tp.date.now("D MMM") %>:** Added.
