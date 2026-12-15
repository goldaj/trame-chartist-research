from pathlib import Path
import contextlib,hashlib,io,json,sys
from math import comb
import numpy as np
from scipy.special import expit
f=Path(sys.argv.pop(1));pin="9356685c581a094ada08595847953647c77e3967f6911a539c35aea7bfb2b9e3"
assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
s=f.read_text()
a="    return expit(k@z.x)"
assert s.count(a)==1
s=s.replace(a,"    audit.setdefault((label,asset),[]).append((F,k,z.x,Y))\n"+a)
a="    for k,d in D.items():"
assert s.count(a)==1
s=s.replace(a,a+"\n        asset=k")
Z={"audit":{}}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(s,str(f),"exec"),Z)
t=Z["T"];o=Z["o"];M=o.astype("datetime64[s]").astype("datetime64[M]")
out={}
for lbl in ("long","short"):
    a,b,c=Z["audit"][lbl,"ETHUSD"]
    Y=a[-1];np.testing.assert_equal(Y,c[-1])
    logit=a[1]@a[2];full=c[1]@c[2];token=c[1][:,-1]*c[2][-1]
    P={"base":expit(logit),"free":expit(full),"same_model_without_token":expit(full-token),"base_plus_token_only":expit(logit+token)}
    for yr in (2020,2021):
        m=(t>=int(np.datetime64(str(yr),"s").astype(int)))&(t<int(np.datetime64(str(yr+1),"s").astype(int)))
        y=Y[m];base=P["base"][m]>.5;K=base==y;w=np.where(y,.5/y.sum(),.5/(~y).sum());nz=c[0][m,-1]!=0
        Q={}
        for k,r in P.items():
            d=(r[m]>.5)!=base;h=K^d
            Q[k]=dict(ba=float(w@h),brier=float(np.square(r[m]-y).mean()),switch=int(sum(d)),
                      repairs=int(sum(d&~K)),harms=int(sum(d&K)),on_nonzero=int(sum(d&nz)))
        sel=(P["free"][m]>.5)!=base
        S=[];prob=1.
        for month in np.unique(M[m]):
            for side in (False,True):
                i=(M[m]==month)&(base==side);n=int(i.sum());x=int(sum(i&sel));e=int(sum(i&~K))
                if not x:continue
                S.append(dict(available=n,errors=e,selected=x,repairs=int(sum(i&sel&~K))))
                prob*=comb(e,x)/comb(n,x) if e>=x else 0
        net=Q["free"]
        if (lbl,yr)==("long",2021):
            assert net["repairs"]==5 and net["harms"]==0 and abs(net["ba"]-.565272)<1e-5
        out[f"{lbl}/{yr}"]=dict(n=len(y),nonzero_token=int(sum(nz)),n_changed_months=len(np.unique(M[m][sel])),
            aggregate_strata=S,hypergeom_all_repairs=prob,scores=Q)
print(json.dumps(dict(pin=pin,result=out),indent=2))
