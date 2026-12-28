import json,re,os,glob,collections
SP="./corpus/"
H=re.compile(r"[\u3400-\u9fff\U00020000-\U0003ffff]")
def ws(b): return json.load(open(SP+"ws/%s.json"%b,encoding="utf-8"))
def pick(b,f=lambda t:True,cut=None):
    out=[]
    for t,x in ws(b).items():
        if t==b or t.endswith("/全覽") or not f(t): continue
        s=x["text"]; out.append((t,cut(s) if cut else s))
    return out
inn=["逍遙遊","齊物論","養生主","人間世","德充符","大宗師","應帝王"]
shi=lambda s:"\n".join(l for l in s.split("\n") if not re.match(r"\s*(毛詩序|.*‧.*‧)",l) and "序：" not in l)
T=[]  # (順, 群, 名, 年代の書き方, [(頁,文)])
def add(g,n,y,p): T.append((g,n,y,p))
add("詩","詩経","西周〜春秋（前11〜前6世紀ごろ）",pick("詩經",cut=shi))
add("儒教","尚書（今文・古文まじり）","西周〜。古文の篇は後の時代の作とされる",pick("尚書"))
add("史","春秋左氏伝","春秋の記録。まとまったのは戦国",pick("春秋左氏傳"))
add("儒教","論語","孔子（前551〜前479）と弟子。編まれたのは戦国〜漢",pick("論語",lambda t:not re.search("序說|知道",t)))
add("墨家","墨子","戦国",pick("墨子"))
add("道家","老子（伝わる版）","戦国〜漢",pick("老子_傳世"))
add("儒教","孟子","孟子（前372ごろ〜前289ごろ）",pick("孟子"))
add("道家","荘子・内篇","荘子（前369ごろ〜前286ごろ）",pick("莊子",lambda t:any(t.endswith(x) for x in inn)))
add("道家","荘子・外篇と雑篇","戦国の後半〜漢の初め",pick("莊子",lambda t:not any(t.endswith(x) for x in inn)))
add("道家","管子・心術上下／白心／内業","戦国",pick("管子",lambda t:re.search("心術|白心|內業|内業",t)))
add("詩","楚辞（屈原のころ）","戦国の終わり",pick("楚辭_屈原"))
add("儒教","荀子","荀子（前3世紀）",pick("荀子",lambda t:"序" not in t))
add("儒教","大学・中庸","戦国〜漢",pick("禮記",lambda t:re.search("/(大學|中庸)$",t)))
add("儒教","周易・繋辞伝","戦国〜漢",pick("周易",lambda t:"繫辭" in t or "系辭" in t or "繋辭" in t))
add("法家","韓非子","韓非（〜前233）",pick("韓非子"))
add("雑家","呂氏春秋","前239年ごろ",pick("呂氏春秋"))
add("道家","淮南子","前139年",pick("淮南子"))
add("医","黄帝内経","漢ごろ（注が混じるかは未確認）",pick("黃帝內經"))
add("詩","古詩十九首","後漢の終わり",pick("古詩十九首"))
add("道教","太平経","後漢〜",pick("太平經"))
add("道教","抱朴子","東晋（317年ごろ）",pick("抱朴子"))
add("詩","陶淵明の詩","東晋〜宋（365ごろ〜427）",pick("陶淵明詩"))
add("詩","王維","唐（701ごろ〜761）",pick("唐詩_王維"))
add("詩","李白","唐（701〜762）",pick("唐詩_李白"))
add("詩","杜甫","唐（712〜770）",pick("全唐詩_杜甫"))
add("詩","寒山","唐",pick("全唐詩_寒山"))
cb=[json.load(open(f,encoding="utf-8")) for f in glob.glob(SP+"cb/*.json")]
strip=lambda s:re.sub(r"[A-Z]+\d+n[A-Za-z]?\d+[A-Za-z]?_p[a-z]?\d+[a-c]\d+","",s)
for d in sorted(cb,key=lambda d:(d["meta"]["time_from"] or 0)):
    m=d["meta"]; add("仏典",m["title"][:16]+"（"+m["work"]+"）","%s〜%s %s"%(m["time_from"],m["time_to"],m["byline"].replace("後漢","").strip()),[(j["juan"],strip(j["text"])) for j in d["juans"]])
C=list("心意識知智性情思想念觀愛慈悲仁義禮信德道理法空無氣天命神受行感應味緣因果業覺悟我自名物事志恕憂樂"); BI=["世界","因緣","自在","慈悲","意識","智慧","平等","心性","無心","虛空","觀","感應"]
R=[["群","名前","年代","字数"]+C+["／"+b for b in BI]]
for g,n,y,p in T:
    s="".join(x for _,x in p); N=len(H.findall(s))
    R.append([g,n,y,N]+[s.count(c) for c in C]+[s.count(b) for b in BI])
json.dump(R,open(SP+"count.json","w",encoding="utf-8"),ensure_ascii=False)
show=list("心意識知性情愛慈仁義信道法空氣天觀緣")
print("1000字あたり"); print("名前|字数|"+"|".join(show))
for r in R[1:]: print("%s|%d|%s"%(r[1],r[3],"|".join("%.1f"%(1000*r[4+C.index(c)]/r[3]) if r[3] else "-" for c in show)))
