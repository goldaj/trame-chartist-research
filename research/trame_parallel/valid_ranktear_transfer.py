"""Aggregate frozen local predictions without refitting."""
import numpy as np
from pathlib import Path
import json,sys
def audit(path,n):
    d=np.load(path)
    t,y,p=(d[k] for k in ("t","y","prior"))
    yr=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    assert len(t)==n and len(np.unique(t))==n and set(yr)==set(range(2017,2022))
    ans={}
    for year in sorted(set(yr)):
        k=yr==year
        row={}
        base=d["base"][k]; yy=y[k]; pr=p[k]
        direction=base>pr
        check=direction==yy
        for key in ("cross","age_long"):
            pred=d[key][k]; hit=(pred>pr)==yy
            a=int((hit&~check).sum()); b=int((~hit&check).sum())
            assert a+b==int(((pred>pr)!=direction).sum())
            ba=lambda z:float(.5*(z[yy].mean()+z[~yy].mean()))
            row[key]=dict(repairs=a,degradations=b,ba_delta=ba(hit)-ba(check),
                brier_delta=float(np.mean((pred-yy)**2)-np.mean((base-yy)**2)))
        ans[str(year)]=row
    return ans
if __name__=="__main__":
    print(json.dumps({h:audit(Path(path),n) for h,path,n in zip(("H1","D1"),sys.argv[1:],(43800,1826))},sort_keys=True,indent=2))
