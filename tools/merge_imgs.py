"""Junta tools/img/*.json en imglist.py (IMGS) y override.json."""
import json, glob, os
IM = {}
OV = {}
for fp in sorted(glob.glob(os.path.join(os.path.dirname(__file__), "img", "*.json"))):
    try:
        d = json.load(open(fp))
    except Exception as e:
        print("JSON roto", fp, e); continue
    for k, v in d.items():
        if k in IM:
            OV.setdefault(k, [])
        IM.setdefault(k, (v.get("wiki", ""), v.get("q", k)))
        for f in v.get("files", []):
            if f and f not in OV.setdefault(k, []):
                OV[k].append(f.replace("File:", "").replace("_", " "))
open(os.path.join(os.path.dirname(__file__), "imglist.py"), "w").write("IMGS = " + json.dumps(IM, ensure_ascii=False, indent=0) + "\n")
json.dump({k: v for k, v in OV.items() if v}, open(os.path.join(os.path.dirname(__file__), "override.json"), "w"), ensure_ascii=False, indent=1)
print(len(IM), "claves")
