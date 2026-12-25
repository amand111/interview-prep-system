"""Check each company's job board for the roles listed in Watchlist.md.

Reads the Rules table in Watchlist.md, fetches live postings (Greenhouse or
Ashby public APIs), keeps the ones that match each rule, and rewrites the
Matches section of the same note. First-seen dates live in .seen.json.
"""
import json
import re
import sys
import urllib.request
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOTE = HERE / "Watchlist.md"
SEEN = HERE / ".seen.json"
NEW_DAYS = 7
START, END = "<!-- matches:start -->", "<!-- matches:end -->"


def parse_rules(text):
    """Return a list of rule dicts from the markdown table under '## Rules'."""
    section = text.split("## Rules", 1)[1].split("\n## ", 1)[0]
    rows = [l for l in section.splitlines() if l.startswith("|")][2:]  # skip header + divider
    rules = []
    for row in rows:
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        if len(cells) < 6:
            continue
        split = lambda s: [w.strip().lower() for w in s.split("/") if w.strip()]
        rules.append({
            "company": cells[0], "board": cells[1].lower(), "slug": cells[2],
            "has": split(cells[3]), "not": split(cells[4]), "loc": split(cells[5]),
        })
    return rules


def fetch_json(url):
    """GET a URL and decode its JSON body."""
    req = urllib.request.Request(url, headers={"User-Agent": "job-watchlist"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def fetch_jobs(board, slug):
    """Return postings as dicts with title, location text, url and posted date."""
    if board == "greenhouse":
        data = fetch_json(f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs?content=true")
        jobs = []
        for j in data["jobs"]:
            offices = " ; ".join(o.get("name", "") for o in j.get("offices", []))
            jobs.append({
                "title": j["title"],
                "location": f'{j.get("location", {}).get("name", "")} ; {offices}',
                "url": j["absolute_url"],
                "posted": (j.get("first_published") or j.get("updated_at") or "")[:10],
            })
        return jobs
    if board == "ashby":
        data = fetch_json(f"https://api.ashbyhq.com/posting-api/job-board/{slug}")
        jobs = []
        for j in data["jobs"]:
            locs = [j.get("location", "")] + [s.get("location", "") for s in j.get("secondaryLocations", [])]
            addr = (j.get("address") or {}).get("postalAddress") or {}
            locs += [addr.get("addressLocality", ""), addr.get("addressCountry", "")]
            jobs.append({
                "title": j["title"],
                "location": " ; ".join(l for l in locs if l),
                "url": j["jobUrl"],
                "posted": (j.get("publishedAt") or "")[:10],
            })
        return jobs
    raise ValueError(f"unknown board {board!r}")


def has_phrase(text, phrase):
    """True if phrase appears in text as whole words ('sr' matches 'Sr.' but not 'Sre')."""
    return re.search(r"(?<![a-z])" + re.escape(phrase) + r"(?![a-z])", text) is not None


def matches(rule, job):
    """True if the job's title and location pass the rule's filters."""
    title, loc = job["title"].lower(), job["location"].lower()
    if not any(has_phrase(title, w) for w in rule["has"]):
        return False
    if any(has_phrase(title, w) for w in rule["not"]):
        return False
    return not rule["loc"] or any(has_phrase(loc, w) for w in rule["loc"])


def render(results, seen, today):
    """Build the markdown for the Matches section."""
    cutoff = (today - timedelta(days=NEW_DAYS)).isoformat()
    lines = [f"*Last run: {today.isoformat()}. 🆕 = first seen in the last {NEW_DAYS} days.*", ""]
    for company, jobs, error in results:
        if error:
            lines.append(f"### {company} · ⚠️ check failed: {error}")
        elif not jobs:
            lines.append(f"### {company} · no matching role")
        else:
            lines.append(f"### {company} · {len(jobs)}")
            for j in sorted(jobs, key=lambda j: seen[j["url"]], reverse=True):
                first = seen[j["url"]]
                flag = "🆕 " if first >= cutoff else ""
                loc = j["location"].split(" ; ")[0] or "location n/a"
                lines.append(f"- {flag}[{j['title']}]({j['url']}) · {loc} · first seen {first}")
        lines.append("")
    return "\n".join(lines).rstrip()


def main():
    """Run every rule, update first-seen dates, and rewrite the note."""
    today = date.today()
    text = NOTE.read_text()
    seen = json.loads(SEEN.read_text()) if SEEN.exists() else {}
    results, new_count = [], 0
    for rule in parse_rules(text):
        try:
            hits = [j for j in fetch_jobs(rule["board"], rule["slug"]) if matches(rule, j)]
            for j in hits:
                if j["url"] not in seen:
                    seen[j["url"]] = today.isoformat()
                    new_count += 1
            results.append((rule["company"], hits, None))
        except Exception as e:  # one bad board should not stop the rest
            results.append((rule["company"], [], str(e)[:80]))
    body = render(results, seen, today)
    text = re.sub(re.escape(START) + ".*?" + re.escape(END),
                  lambda _: f"{START}\n{body}\n{END}", text, flags=re.S)
    NOTE.write_text(text)
    SEEN.write_text(json.dumps(seen, indent=1, sort_keys=True))
    total = sum(len(r[1]) for r in results)
    print(f"{total} matching roles, {new_count} not seen before.")


if __name__ == "__main__":
    sys.exit(main())
