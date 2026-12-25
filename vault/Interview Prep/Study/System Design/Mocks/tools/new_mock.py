"""Create a Hello Interview-style mock canvas (Obsidian Excalidraw file) with labelled, locked sections.

Usage: python3 new_mock.py "<Problem>" "<prompt text>" [out_dir]
Creates out_dir/<Problem> (<date>)/<Problem> (<date>).excalidraw.md; put the review note
'<Problem> (<date>).md' in the same folder.
"""
import json, random, sys, time, os, string

def _id():
    """Return a random 8-char element id."""
    return "".join(random.choices(string.ascii_letters + string.digits, k=8))

def _base(kind, x, y, w, h, **kw):
    """Return the fields every Excalidraw element needs."""
    e = dict(id=_id(), type=kind, x=x, y=y, width=w, height=h, angle=0,
             strokeColor="#1e1e1e", backgroundColor="transparent", fillStyle="solid",
             strokeWidth=1, strokeStyle="solid", roughness=1, opacity=100, groupIds=[],
             frameId=None, roundness=None, seed=random.randint(1, 2**31), version=1,
             versionNonce=random.randint(1, 2**31), isDeleted=False, boundElements=[],
             updated=int(time.time() * 1000), link=None, locked=False)
    e.update(kw)
    return e

def text(x, y, s, size=20, color="#1e1e1e", locked=True):
    """Return a free text element sized roughly to its content."""
    lines = s.split("\n")
    w = max(len(l) for l in lines) * size * 0.55 + 10
    h = len(lines) * size * 1.25
    return _base("text", x, y, w, h, strokeColor=color, locked=locked, text=s, rawText=s,
                 originalText=s, fontSize=size, fontFamily=2, textAlign="left",
                 verticalAlign="top", containerId=None, lineHeight=1.25, baseline=int(size * 0.9))

def box(x, y, w, h, fill, stroke="#868e96"):
    """Return a locked, lightly filled section rectangle."""
    return _base("rectangle", x, y, w, h, backgroundColor=fill, strokeColor=stroke,
                 strokeStyle="dashed", roundness={"type": 3}, locked=True, opacity=60)

SECTIONS = [
    # (title, hint, x, y, w, h, fill)
    ("1. Functional requirements  (~4 min)", "Top 3-4 'Users should be able to...'\nSay what's out of scope.", 0, 260, 560, 520, "#e7f5ff"),
    ("2. Non-functional + scale  (~4 min)", "Guarantees (delivery, consistency),\nlatency, availability.\nPropose numbers, do the math.", 600, 260, 560, 520, "#fff4e6"),
    ("3. Core entities  (~2 min)", "Nouns: tables / objects.\nKey fields only.", 1200, 260, 460, 520, "#ebfbee"),
    ("4. API  (~4 min)", "REST: METHOD /resource -> response.\nNouns in URLs, no verbs.", 1700, 260, 560, 520, "#f3f0ff"),
    ("5. High-level design  (~12 min)", "Draw boxes + arrows. Walk each functional requirement\nthrough the diagram, one at a time.", 0, 830, 1660, 900, "#f8f9fa"),
    ("6. Deep dives  (~10 min)", "Hardest parts + failures:\nscale hot spots, crashes, duplicates,\nconsistency. Show the fix on the diagram.", 1700, 830, 560, 900, "#fff0f6"),
]

def build(problem, prompt):
    """Return (elements, text_elements) for the canvas."""
    els = [text(0, 0, f"Mock: {problem}", 36, locked=True),
           text(0, 60, prompt, 20, "#495057"),
           text(0, 200, "Write inside each box. Tell Claude in chat when you finish a section.", 16, "#868e96")]
    for title, hint, x, y, w, h, fill in SECTIONS:
        els.append(box(x, y, w, h, fill))
        els.append(text(x + 16, y + 12, title, 22))
        els.append(text(x + 16, y + 48, hint, 15, "#868e96"))
    return els

def write(problem, prompt, out_dir):
    """Write '<problem> (<date>)/<problem> (<date>).excalidraw.md' and return its path (never overwrites).

    Each attempt gets its own folder so the canvas and its review note sit together,
    never as same-named files side by side in Mocks/.
    """
    els = build(problem, prompt)
    date = time.strftime("%-d %b")
    attempt = f"{problem} ({date})"
    folder = os.path.join(out_dir, attempt)
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, f"{attempt}.excalidraw.md")
    if os.path.exists(path):
        raise SystemExit(f"exists: {path}")
    txt = "\n\n".join(f'{e["text"]} ^{e["id"]}' for e in els if e["type"] == "text")
    scene = {"type": "excalidraw", "version": 2, "source": "https://github.com/zsviczian/obsidian-excalidraw-plugin",
             "elements": els, "appState": {"gridSize": None, "viewBackgroundColor": "#ffffff", "currentItemFontFamily": 2}, "files": {}}
    md = ("---\n\nexcalidraw-plugin: parsed\ntags: [excalidraw, mock]\n\n---\n"
          "==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠==\n\n\n"
          f"# Excalidraw Data\n\n## Text Elements\n{txt}\n\n%%\n## Drawing\n```json\n"
          f"{json.dumps(scene, indent=1)}\n```\n%%\n")
    open(path, "w", encoding="utf-8").write(md)
    return path

if __name__ == "__main__":
    out = sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.path.dirname(__file__), "..")
    print(write(sys.argv[1], sys.argv[2], os.path.abspath(out)))
