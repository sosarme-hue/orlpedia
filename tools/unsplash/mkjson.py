import json,sys
d={}
for l in open(sys.argv[1],encoding='utf-8'):
    l=l.rstrip('\n')
    if not l: continue
    k,i,u,a,un,p,de=l.split('\t')
    d[k]={"id":i,"url":u,"artist":a,"username":un,"page":p,"desc":de}
ids=[v["id"] for v in d.values()]
assert len(ids)==len(set(ids)),"dup"
json.dump(d,open(sys.argv[2],'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(d))
