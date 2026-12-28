import cbeta, json, re, sys
L = [("盛者必衰","T0245",None),("會必有離","T0389",None),("自業自得","T0721",None),("單刀直入","T2076",None),("能所不二","T1853",None),("物我一如","T2076",None),("賓主歷然","T1985",None),("客塵","T0475",None),("無為自然","T0361",None),("自由自在","T0026",None),("唯我為尊","T0184",None),("唯我獨尊","T2087",None),("龍頭蛇尾","T2076",None),("懸羊頭賣狗肉","T2005",None),("電光石火","T2003",None),("言語道斷","T1509",None),("異口同音","T0263",None),("以心傳心","T2015",None),("主客","T1804",None),("主客","T1985",None)]
out = {}
for q, w, j in L:
    try:
        n0, rs0 = cbeta.search(q)
        j = next((x['juan'] for x in rs0 if x['work'] == w), None)
        d = cbeta.kwic(q, w, j)
        rs = d.get("results", [])
        k = rs[0].get("kwic") if rs else None
        out[q + "|" + w] = dict(n=d.get("num_found"), juan=j, lb=rs[0].get("lb") if rs else None, kwic=k)
        print(q, w, d.get("num_found"), re.sub(r"<[^>]+>", "", k or "")[:90])
    except Exception as e:
        print(q, w, "ERR", str(e)[:80])
json.dump(out, open("kwic.json", "w", encoding="utf-8"), ensure_ascii=False)
