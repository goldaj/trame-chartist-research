import json
from pathlib import Path
import numpy as np

def audit(y,pri,Q,gate):
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    small=(Q[2]>pri)==y
    out={}
    for name,i in [("CUT",0),("sticky",3)]:
        base=(Q[i]>pri)==y
        d=small.astype(int)-base
        out[name]=[]
        for m in (gate,~gate):
            out[name].append(dict(n=int(m.sum()),contribution=float(w[m]@d[m]),
                conditional=float((d[m&y].mean()+d[m&~y].mean())/2),
                fixes=int((m&small&~base).sum()),harms=int((m&base&~small).sum())))
    print(json.dumps(out))

if __name__=="__main__":
    src=Path("../tmp-h1-barrier-resync/check.py").read_text()
    before='    print(json.dumps(dict(support=total'
    assert src.count(before)==1
    src=src.replace(before,"    audit(y[jj],pri[jj],np.concatenate(joined_q,axis=1),np.array([np.any(s[4]) for yy in range(2018,2022) for _,s in data[yy]]))\n"+before)
    exec(compile(src,"check.py","exec"),dict(__name__="__main__",audit=audit))
