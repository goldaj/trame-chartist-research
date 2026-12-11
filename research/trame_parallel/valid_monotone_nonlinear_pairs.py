import json,sys,numpy as np
ARMS=["duration_long","labelcount_long","anylinear_long","dominance_long","matched_long","base"]
def one(path,n):
    with np.load(path,allow_pickle=False) as d:
        assert len(d["t"])==n and np.all(d["t"]<1640995200) and np.all(np.diff(d["t"])>0)
        y=d["y"].astype(bool); p=d["prior"]; a=d["cross"]>p; out={}
        for arm in ARMS:
            b=d[arm]>p; cc=int(((a==y)&(b!=y)).sum()); ne=int(((a!=y)&(b==y)).sum())
            total=int((a!=b).sum()); assert total==cc+ne
            out[arm]=dict(changes=total,corrected=cc,new_errors=ne,maximum_probability_difference=float(np.abs(d["cross"]-d[arm]).max()))
    return out
print(json.dumps(dict(H1=one(sys.argv[1],43800),D1=one(sys.argv[2],1826)),sort_keys=True,indent=2))
