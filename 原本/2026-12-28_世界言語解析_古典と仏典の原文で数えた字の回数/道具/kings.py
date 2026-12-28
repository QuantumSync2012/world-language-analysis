import urllib.request,re,html,json,time
UA={"User-Agent":"ResearchReader/1.0 (text study)"}
def page(t): return urllib.request.urlopen(urllib.request.Request("https://en.wikipedia.org/wiki/"+t,headers=UA),timeout=90).read().decode("utf-8","replace")
def tables(s):
    out=[]
    for m in re.finditer(r"<table[^>]*>(.*?)</table>",s,flags=re.S):
        rows=[]
        for r in re.findall(r"<tr[^>]*>(.*?)</tr>",m.group(1),flags=re.S):
            cells=[]
            for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>",r,flags=re.S):
                c=re.sub(r"<(style|script|sup)[^>]*>.*?</\1>","",c,flags=re.S); c=re.sub(r"<br\s*/?>"," ",c); cells.append(re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>","",c))).strip())
            if cells: rows.append(cells)
        cap=re.sub(r"\s+"," ",re.sub(r"<[^>]+>","",s[max(0,m.start()-3000):m.start()]))[-160:]
        out.append((cap,rows))
    return out
import urllib.parse
P={}
for t in ["Xia–Shang–Zhou_Chronology_Project","List_of_Chinese_monarchs","Zhongshan_(state)"]:
    P[t]=tables(page(urllib.parse.quote(t))); time.sleep(2)
json.dump(P,open("./kings.json","w"),ensure_ascii=False)
for cap,rows in P["Xia–Shang–Zhou_Chronology_Project"]:
    if len(rows)>15: print("== 即位年の3つの説 =="); [print(" | ".join(r)) for r in rows]
print("== 君主一覧の表 ==")
for i,(cap,rows) in enumerate(P["List_of_Chinese_monarchs"]):
    if len(rows)>1: print(i,len(rows),"|",cap[-60:],"|",rows[0][:5],"|",[c[:30] for c in rows[1][:4]])
