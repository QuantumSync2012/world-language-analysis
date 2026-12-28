# ページに入れる数の表を作る
import json, ng
from build import load_records, BAD, ngstat

def dec_counts(k, lo=1870, hi=1990):
    y = ng.years(k)
    d = {}
    for a, b in y.items():
        if a in BAD or a < lo or a > hi + 9:
            continue
        d[a // 10 * 10] = d.get(a // 10 * 10, 0) + b
    return d

BASE = dec_counts("こと")

def rate(k):
    d = dec_counts(k)
    return {a: (1e6 * d.get(a, 0) / BASE[a]) for a in BASE}

def table(words, decs=(1870, 1880, 1890, 1900, 1910, 1920, 1930, 1940, 1950, 1960, 1970, 1980, 1990), norm=False, label=None):
    head = "| 言葉 | " + " | ".join("%d年代" % a for a in decs) + " |\n|---|" + "---:|" * len(decs) + "\n"
    out = head
    for w in words:
        d = rate(w) if norm else dec_counts(w)
        cells = []
        for a in decs:
            v = d.get(a, 0)
            cells.append(("%.1f" % v if v < 100 else "%.0f" % v) if norm else format(int(v), ","))
        out += "| %s | %s |\n" % ((label or {}).get(w, w), " | ".join(cells))
    return out

if __name__ == "__main__":
    print(table(["ことわざ", "俚諺", "格言", "金言", "故事成語", "故事熟語", "成語", "四字句", "四字の熟語", "四字熟語", "四文字熟語"]))
    print(table(["ことわざ", "俚諺", "格言", "故事成語", "故事熟語", "四字の熟語", "四字熟語"], norm=True))
    print(table(["主観", "客観", "主客", "主客合一", "主客未分", "主客一如", "主客の対立", "物我一如", "能所", "賓主"]))
    y = ng.years("四字熟語")
    print({a: y.get(a, 0) for a in range(1950, 1961)})
    print({a: y.get(a, 0) for a in range(1975, 1997)})
    R = load_records()
    from collections import Counter
    for kind in ("K", "Y"):
        c = Counter(r["shift"] for r in R if r["kind"] == kind)
        print(kind, sum(c.values()), dict(c))
    print("こと 10年ごと", {a: BASE[a] for a in sorted(BASE)})
