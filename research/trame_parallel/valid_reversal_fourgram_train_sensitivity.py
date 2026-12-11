import json,sys,numpy as np
from research.token_grammar.wickchoir import summary
from research.token_grammar import triscope as tr
def audit(path,n):
    with np.load(path,allow_pickle=False) as d:
        t,y,p=d["t"],d["y"],d["prior"]
        assert len(t)==n and np.all(t<1640995200) and np.all(np.diff(t)>0)
        base=d["base"]; years=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
        out={}
        for w,k in (("primary","cross"),("short","front_short"),("early","front_early")):
            v=d[k];z=summary(t,y,p,{"cross":v,"base":base,"return3":d["return3_"+("long" if w=="primary" else w)]})
            ct=tr.confusion(y,v,p); cb=tr.confusion(y,base,p)
            leave={str(year):float(tr.ba(ct[years!=year].sum(0))-tr.ba(cb[years!=year].sum(0))) for year in np.unique(years)}
            out[w]=dict(z["scores"]["cross"],**z["paired_month"]["cross-base"],leave_one_year_out=leave,return3=z["paired_month"]["cross-return3"],brier_base=z["scores"]["base"]["brier"])
        return out
print(json.dumps({"H1":audit(sys.argv[1],43800),"D1":audit(sys.argv[2],1826)},sort_keys=True,indent=2))

