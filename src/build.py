import json, os, sys
d = os.path.dirname(os.path.abspath(__file__))
items = []
for k in "hsdlfmvgaocrnb":
    p = os.path.join(d, k + ".json")
    if not os.path.exists(p):
        print("missing", k); continue
    arr = json.load(open(p, encoding="utf-8"))
    for x in arr:
        x["cat"] = k
        for f in ("q_ar", "a_ar", "q_ru", "a_ru", "q_de", "a_de", "q_en", "a_en"):
            assert x.get(f, "").strip(), (x.get("id"), f)
    print(k, len(arr))
    items += arr
print("total", len(items))
tpl = open(os.path.join(d, "tpl.html"), encoding="utf-8").read()
out = tpl.replace("/*DATA*/", json.dumps(items, ensure_ascii=False))
dest = sys.argv[1]
os.makedirs(os.path.dirname(dest), exist_ok=True)
open(dest, "w", encoding="utf-8").write(out)
json.dump(items, open(os.path.join(os.path.dirname(dest), "coptic_350_qa.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("written", dest)
