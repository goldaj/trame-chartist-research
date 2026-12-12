import runpy,sys,json
from pathlib import Path
from hashlib import sha256
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.goldnumeraire_803_719 import load
from research.trame_parallel.valid_midnight_marker import check_midnight
_,grammar,folder=sys.argv;sys.argv=[grammar]
g=runpy.run_path(grammar);parse=g["parse"];read=g["read"]
tt,xx=read("H1",Path("input"),3600);close=dict(zip(tt,xx[:,3]));H=3600;D=24*H
assert sha256(tr.files(Path("input"),"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
bars={z:close[z] for z in tt if z%D==0 and all(z-i*H in close for i in range(24))}
gold,pins,bad,zero,_=load(Path(folder))
d,pin=tr.daily_record(Path("."),38)
t,y,p,q=[d[k] for k in ("t","y","prior","additive")];o=t-D
assert pin=="d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b" and len(t)==1826 and t.max()<1640995200
assert all(bool(z)==(bars[r]>bars[r-D]) for r,z in zip(t,y))
check_midnight(int(o[-27]))
y=y.astype(bool);base=q>p
def rr(p,x,h): return np.log(p[x]/p[x-h])
native=[z for z in sorted(bars) if z-D in bars]
common=[z for z in native if all(t in close and t in gold for t in (z-2*H,z-D-2*H))]
def tags(x,v):
    val=np.rint(1e4*np.array(v)).astype(int)
    return {t*24:s for t,s,n in parse(val,[int(t)//24 for t in x],"signed")}
u=tags(native,[rr(bars,z,D) for z in native])
b=np.array([rr(close,z-2*H,D) for z in common])
g=np.array([rr(gold,z-2*H,D) for z in common])
sep=tags(common,g); usd=tags(common,b);ratio=tags(common,b-g)
conf={t:s for t,s in usd.items() if sep.get(t)==s}
m=o.astype("datetime64[s]").astype("datetime64[M]")
rng=np.random.default_rng(20261212)
def work(mask,arms):
    zkeys=np.unique(m[mask]);idx=np.searchsorted(zkeys,m[mask]);p0=p[mask];q0=q[mask];t0=o[mask];yy=y[mask];baseline=q0>p0
    z=rng.integers(len(zkeys),size=(2000,len(zkeys)))
    def score(p0,q):
        h=q>p0
        counts=np.stack([np.bincount(idx,weights=k,minlength=len(zkeys)) for k in (h&yy,yy,~h&~yy,~yy)],axis=1)
        def ba(a):return (a[...,0]/a[...,1]+a[...,2]/a[...,3])/2
        return float(ba(counts.sum(0))),ba(counts[z].sum(axis=1))
    s0,boot0=score(p0,q0)
    out={}
    for k,v in arms.items():
        w=np.array([v.get(i,0) for i in t0]); h=np.where(w!=0,np.clip(p0+w*np.maximum(abs(q0-p0),.01),0,1),q0)
        s,boot=score(p0,h);r=h>p0
        out[k]=dict(ba=s,brier=float(np.mean((h-yy)**2)),closes=int(sum(w!=0)),fixed=int(sum((r==yy)&(baseline!=yy))),harmed=int(sum((r!=yy)&(baseline==yy))),delta95=list(np.quantile(boot-boot0,[.025,.975])))
    return dict(n=int(mask.sum()),months=len(zkeys),stats=out)
out={"full":work(np.ones(len(t),bool),{"TWIN":{},"USD":u}),"common":work(np.isin(o,common),{"TWIN":{},"USD":usd,"ratio":ratio,"separate_agreement":conf})}
print(json.dumps(out,sort_keys=True))
