import json, os, re, sys, difflib
d = os.path.dirname(os.path.abspath(__file__))
KEYS = sys.argv[1] if len(sys.argv) > 1 else "hsdlfmvgaocrnb"
LAT = re.compile(r"\b(?![IVXLC]+\b)[A-Za-z]{2,}")
CYR = re.compile(r"[\u0400-\u04FF]")
ARA = re.compile(r"[\u0600-\u06FF]")
BAN = re.compile(r"mono ?phys|монофиз|مونوفيز", re.I)
allq = []
problems = 0
for k in KEYS:
    p = os.path.join(d, k + ".json")
    if not os.path.exists(p):
        print("MISSING", k); continue
    arr = json.load(open(p, encoding="utf-8"))
    if len(arr) != 25: print(k, "count", len(arr)); problems += 1
    for i, x in enumerate(arr, 1):
        exp = f"{k}{i:02d}"
        if x.get("id") != exp: print(k, "id", x.get("id"), "expected", exp); problems += 1
        if x.get("cat") != k: print(x.get("id"), "cat", x.get("cat")); problems += 1
        for f in ("q_ar","a_ar","q_ru","a_ru","q_de","a_de","q_en","a_en"):
            v = x.get(f, "")
            if not v.strip(): print(x["id"], f, "EMPTY"); problems += 1; continue
            msg = []
            if BAN.search(v): msg.append("BANNED WORD")
            if f.endswith(("_ru", "_ar")) and LAT.search(v): msg.append("latin: " + ",".join(LAT.findall(v)[:5]))
            if f.endswith(("_de", "_en", "_ar")) and CYR.search(v): msg.append("cyrillic")
            if f.endswith(("_de", "_en", "_ru")) and ARA.search(v): msg.append("arabic")
            if msg: print(x["id"], f, "; ".join(msg)); problems += 1
        allq.append((x["id"], x["q_en"].lower()))
for i in range(len(allq)):
    for j in range(i + 1, len(allq)):
        r = difflib.SequenceMatcher(None, allq[i][1], allq[j][1]).ratio()
        if r > 0.8: print("SIMILAR", allq[i][0], allq[j][0], round(r, 2), "|", allq[i][1], "|", allq[j][1])
print("items", len(allq), "problems", problems)
