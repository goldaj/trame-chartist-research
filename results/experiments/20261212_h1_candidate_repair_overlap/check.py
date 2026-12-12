import runpy,sys,json
import numpy as np
from itertools import combinations
_,stack,stackg,bar,bargr,vix,vixprefix=sys.argv
def load(a,b):
    sys.argv=[a,b]
    return runpy.run_path(a)
s=load(stack,stackg);r=load(bar,bargr);w=load(vix,vixprefix)
t,y,p,q=[s[k] for k in ("t","y","p","q")]
for a in (r,w):
    for k in ("t","y","p","q"):assert np.array_equal(s[k],a[k])
base=q>p
def override(q,p,z):
    return np.where(z!=0,np.clip(p+z*np.maximum(abs(q-p),.01),0,1),q)>p
c={"stack":override(q,p,s["signals"]["signed"]),"barrier":base.copy(),"vix":w["arms"]["slope"][0]>p}
ix=r["ix"];c["barrier"][ix]=override(q[ix],p[ix],r["signals"]["m1"])
def ba(f):return float((f[y].mean()+(~f[~y]).mean())/2)
b=ba(base)
reps={k:(f==y)&(base!=y) for k,f in c.items()}
harms={k:(f!=y)&(base==y) for k,f in c.items()}
union=np.logical_or.reduce(list(reps.values()))
opt=ba(np.where(union,y,base))
flip=np.array([v!=base for v in c.values()]).sum(0)>=2
cons=np.where(flip,~base,base)
return_val=dict(n=len(y),baseline=b,upper=opt,min_weighted_share=(.60-b)/(opt-b),union=int(union.sum()),
    unique={k:int(sum(v&~np.logical_or.reduce([z for kk,z in reps.items() if kk!=k]))) for k,v in reps.items()},
    arms={k:dict(fixed=int(reps[k].sum()),harmed=int(harms[k].sum()),ba=ba(c[k])) for k in c},
    intersections={k+"_"+z:int((reps[k]&reps[z]).sum()) for k,z in combinations(c,2)},
    consensus=dict(ba=ba(cons),repair=int(sum(flip&(base!=y))),harm=int(sum(flip&(base==y)))))
print(json.dumps(return_val,sort_keys=True))
