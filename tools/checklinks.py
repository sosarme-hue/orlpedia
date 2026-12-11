import os,re,sys,html,urllib.parse
D=sys.argv[1]; bad={}; ext=set()
for root,_,fs in os.walk(D):
    for f in fs:
        if not f.endswith(".html"): continue
        p=os.path.join(root,f); s=open(p,encoding="utf-8").read()
        for m in re.finditer(r'(?:href|src)="([^"]+)"',s):
            u=html.unescape(m.group(1))
            if u.startswith(("http://","https://")): ext.add(u); continue
            if u.startswith(("mailto:","#","data:","javascript:")): continue
            u=urllib.parse.unquote(u.split("#")[0].split("?")[0])
            if not u: continue
            t=os.path.normpath(os.path.join(D,u.lstrip("/")) if u.startswith("/") else os.path.join(root,u))
            if os.path.isdir(t): t=os.path.join(t,"index.html")
            if not os.path.exists(t): bad.setdefault(u,set()).add(os.path.relpath(p,D))
for u,ps in sorted(bad.items()): print("BROKEN",u,"<-",len(ps),sorted(ps)[:3])
open(os.path.join(os.path.dirname(__file__),"ext_links.txt"),"w").write("\n".join(sorted(ext)))
print(len(bad),"broken;",len(ext),"external")
