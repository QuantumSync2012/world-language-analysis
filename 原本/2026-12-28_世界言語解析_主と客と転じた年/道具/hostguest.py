import re
B="./texts/"
for f in ["04_論語.txt","07_孟子.txt"]:
    s=open(B+f,encoding="utf-8").read()
    print("=====",f,len(s),{c:s.count(c) for c in "主客賓"},"空の引用",s.count("「」"))
    for m in re.finditer("[主客賓]",s):
        a=max(s.rfind("。",0,m.start()),s.rfind("\n",0,m.start()))+1
        b=s.find("。",m.end()); b=len(s) if b<0 else b+1
        print(m.group(),"|",s[a:b].replace("\n","⏎")[:130])
