from pathlib import Path
import hashlib,json,sys
import numpy as np
from research.token_grammar.triscope import fit
f=Path(sys.argv[1]);raw=f.read_bytes();pin="b2dda10c974c4c82719d33b924f2c4e14866d1645efcdf0acd888b7d76786323"
assert hashlib.sha256(raw).hexdigest()==pin
src=raw.decode()
src=src[:src.index('cut=int(np.datetime64("2021"')]
src=src.replace('PINS={2020:', 'PINS={2019:"0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c",2020:')
B={}
exec(compile(src,str(f),"exec"),B)
t,o,y,p,q,ok,X=[B[k] for k in ("t","o","y","p","q","ok","X")];H=3600
assert len(y)==43800 and max(t)<1640995200
masks={"common":X[:,:4],"first":X[:,:6],"extrema":np.c_[X[:,:4],X[:,6:]]}
res={}
def at(y):return int(np.datetime64(str(y),"s").astype(int))
for label,lo,yr in [("2019_to_2020",2019,2020),("2020_to_2021",2020,2021),("2019_20_to_2021",2019,2021)]:
    train=ok&(o>=at(lo)+H)&(t<at(yr)-24*H)
    m=(o>=at(yr))&(t<at(yr+1));ev=ok&m
    yy=y[m];B0=(q[m]>p[m])==yy
    _,g=np.unique(o[m]//604800,return_inverse=True)
    N=np.c_[np.bincount(g,weights=yy),np.bincount(g,weights=~yy)]
    rg=np.random.default_rng(20261215);J=rg.integers(len(N),size=(1200,len(N)));Q=N[J].sum(1)
    def ci(v):
        U=np.c_[np.bincount(g,weights=v*yy),np.bincount(g,weights=v*~yy)]
        return np.quantile(100*(U[J].sum(1)/Q).mean(1),[.025,.975]).tolist()
    D={};Hit={}
    for l,P0 in [("CUT",None),*masks.items()]:
        w=q.copy()
        if P0 is not None:w[ev]=fit(P0,q,y,train,ev)
        w=w[m];h=(w>p[m])==yy;Hit[l]=h;v=h.astype(int)-B0.astype(int)
        D[l]=dict(ba=float((h[yy].mean()+h[~yy].mean())/2),brier=float(np.square(w-yy).mean()),
                  repair=int(sum(h&~B0)),harm=int(sum(~h&B0)),ci_pp=ci(v))
    dual=m&ok&(X[:,2]==1);both=dual&(X[:,5]==1)&(X[:,7]==1)
    res[label]=dict(n=int(sum(m)),eligible=int(sum(ev)),train=int(sum(train)),dual=int(dual.sum()),
      both_determined=int(both.sum()),opposite=int(sum(both&(X[:,4]!=X[:,6]))),
      first_vs_extrema_ci_pp=ci(Hit["first"].astype(int)-Hit["extrema"].astype(int)),scores=D)
s=res["2020_to_2021"];assert s["train"]==8734 and (s["scores"]["first"]["repair"],s["scores"]["first"]["harm"])==(47,50)
print(json.dumps(dict(input_pins=B["PINS"],parent=pin,result=res),indent=2))
