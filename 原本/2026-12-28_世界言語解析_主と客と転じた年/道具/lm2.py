import ws,json,re
T=["論語/"+x for x in "學而第一 為政第二 八佾第三 里仁第四 公冶長第五 雍也第六 述而第七 泰伯第八 子罕第九 鄉黨第十 先進第十一 顏淵第十二 子路第十三 憲問第十四 衛靈公第十五 季氏第十六 陽貨第十七 微子第十八 子張第十九 堯曰第二十".split()]
M=["孟子/"+a+b for a in "梁惠王 公孫丑 滕文公 離婁 萬章 告子 盡心".split() for b in "上下"]
d=ws.texts("zh.wikisource.org",T+M)
extra=ws.prefix("zh.wikisource.org","孟子/")
print("孟子の頁",extra[:40])
extra2=[x for x in ws.prefix("zh.wikisource.org","四書章句集註/") ]
print("集註の頁",extra2[:40])
json.dump(d,open("raw/lunyu_mengzi_v2.json","w",encoding="utf-8"),ensure_ascii=False)
for grp in (T,M):
    print("在る",sum(1 for k in grp if d.get(k)),"/",len(grp),"無い",[k for k in grp if not d.get(k)][:6])
def cl(s):
    s=re.sub(r"\{\{另2?\|([^|{}]*)\|[^{}]*\}\}",r"\1",s); s=re.sub(r"<ref.*?</ref>","",s,flags=re.S); s=re.sub(r"\{\{[^{}]*\}\}","",s); s=re.sub(r"<[^>]+>","",s); return s
for grp in (T,M):
    n={c:0 for c in "主客賓"}
    for k in grp:
        if not d.get(k): continue
        s=cl(d[k]["text"])
        for m in re.finditer("[主客賓]",s):
            n[m.group()]+=1; print(k,m.group(),"|",s[max(0,m.start()-14):m.end()+14].replace("\n","⏎"))
    print("計",n)
