import json,sys,numpy as np
from research.token_grammar.wickchoir import summary
def audit(path,n):
    with np.load(path,allow_pickle=False) as d:
        t,y,p=d["t"],d["y"],d["prior"]
        assert len(t)==n and np.all(t<1640995200) and np.all(np.diff(t)>0)
        base=d["base"]; out={}
        for arm in ("firstcycle","reciprocity"):
            for window in ("long","short","early"):
                key=arm+"_"+window;v=d[key];za=v>p;zb=base>p
                s=summary(t,y,p,{"cross":v,"base":base,"duration":d["duration_"+window]})
                out[key]=dict(s["scores"]["cross"],**s["paired_month"]["cross-base"],corrected=int(((za==y)&(zb!=y)).sum()),new_errors=int(((za!=y)&(zb==y)).sum()))
        return out
print(json.dumps({"H1":audit(sys.argv[1],43800),"D1":audit(sys.argv[2],1826)},sort_keys=True,indent=2))
