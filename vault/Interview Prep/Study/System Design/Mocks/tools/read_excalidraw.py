"""Read an Obsidian Excalidraw .md file and print its shapes, text and arrows (handles compressed-json)."""
import json, re, sys

KEY = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/="

def lz_decompress_b64(s):
    """Decompress an LZString compressToBase64 string."""
    if not s: return ""
    val = lambda i: KEY.index(s[i])
    length, reset = len(s), 32
    dictionary = {0: 0, 1: 1, 2: 2}
    enlarge, dict_size, num_bits = 4, 4, 3
    data = {"val": val(0), "pos": reset, "idx": 1}
    def bits(n):
        r, p = 0, 1
        for _ in range(n):
            resb = data["val"] & data["pos"]
            data["pos"] >>= 1
            if data["pos"] == 0:
                data["pos"] = reset
                data["val"] = val(data["idx"]) if data["idx"] < length else 0
                data["idx"] += 1
            r |= (1 if resb > 0 else 0) * p
            p <<= 1
        return r
    nxt = bits(2)
    if nxt == 2: return ""
    c = chr(bits(8 if nxt == 0 else 16))
    dictionary[3] = c; w = c; result = [c]
    while True:
        if data["idx"] > length: return ""
        c = bits(num_bits)
        if c in (0, 1):
            dictionary[dict_size] = chr(bits(8 if c == 0 else 16)); dict_size += 1
            c = dict_size - 1; enlarge -= 1
        elif c == 2:
            return "".join(result)
        if enlarge == 0:
            enlarge = 2 ** num_bits; num_bits += 1
        if c in dictionary: entry = dictionary[c]
        elif c == dict_size: entry = w + w[0]
        else: return None
        result.append(entry)
        dictionary[dict_size] = w + entry[0]; dict_size += 1
        enlarge -= 1; w = entry
        if enlarge == 0:
            enlarge = 2 ** num_bits; num_bits += 1

def load_elements(path):
    """Return the list of Excalidraw elements from the .md file."""
    src = open(path, encoding="utf-8").read()
    m = re.search(r"```compressed-json\n(.*?)```", src, re.S)
    if m:
        data = json.loads(lz_decompress_b64(re.sub(r"\s", "", m.group(1))))
    else:
        m = re.search(r"```json\n(.*?)```", src, re.S)
        data = json.loads(m.group(1))
    return [e for e in data["elements"] if not e.get("isDeleted")]

def summarize(path):
    """Print text (by container), shapes and arrow connections in reading order."""
    els = load_elements(path)
    by_id = {e["id"]: e for e in els}
    def label(eid):
        e = by_id.get(eid)
        if not e: return "?"
        for t in els:
            if t["type"] == "text" and t.get("containerId") == eid:
                return t["text"].replace("\n", " ")[:40]
        return f'{e["type"]}@({int(e["x"])},{int(e["y"])})'
    print("## Shapes / text")
    for e in sorted(els, key=lambda e: (round(e["y"] / 50), e["x"])):
        if e["type"] == "text":
            print(f'[text {int(e["x"])},{int(e["y"])}] {e["text"]}')
        elif e["type"] in ("rectangle", "ellipse", "diamond", "frame"):
            print(f'[{e["type"]} {int(e["x"])},{int(e["y"])} {int(e["width"])}x{int(e["height"])}] {label(e["id"])}')
    print("## Arrows")
    for e in els:
        if e["type"] in ("arrow", "line"):
            s = (e.get("startBinding") or {}).get("elementId")
            t = (e.get("endBinding") or {}).get("elementId")
            lbl = next((x["text"] for x in els if x["type"] == "text" and x.get("containerId") == e["id"]), "")
            print(f'{label(s) if s else "(free)"} -> {label(t) if t else "(free)"} {lbl}')

if __name__ == "__main__":
    summarize(sys.argv[1])
