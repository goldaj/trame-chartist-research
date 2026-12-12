import runpy,sys,json
from datetime import datetime,timezone
import numpy as np
from scipy.stats import beta
_,stack,gstack,gold,vix,gvix,prefix,bar,hbar,gbar=sys.argv
def load(a,*bs):
    sys.argv=[a,*bs]
    return runpy.run_path(a)
s=load(stack,gstack,gold);v=load(vix,gvix,prefix);b=load(bar,hbar,gbar)
t,y,p,q,o=[s[k] for k in ("t","y","p","q","o")]
for a in (v,b):
    for k in ("t","y","p","q","o"):assert np.array_equal(s[k],a[k])
y=y.astype(bool);base=q>p
def override(q,p,z):
    return np.where(z!=0,np.clip(p+z*np.maximum(abs(q-p),.01),0,1),q)>p
c={"stack":override(q,p,np.array([s["u"].get(i,0) for i in o])),"vix":v["arms"]["area"]>p,"barrier":base.copy()}
i=b["ix"];c["barrier"][i]=override(q[i],p[i],b["sigs"]["m1"])
votes=np.sum([f!=base for f in c.values()],axis=0)
ts=lambda k:int(datetime.fromisoformat(k).replace(tzinfo=timezone.utc).timestamp())
train=(o>=ts("2021-01-01"))&(t<=ts("2021-06-23"))
ev=o>=ts("2021-07-01")
assert train.sum()>160 and ev.sum()>175
def fit(lab):
    out={}
    for dr in (0,1):
        for v in (1,2):
            rows=train&(base==dr)&((votes==1) if v==1 else (votes>=2))
            n=int(rows.sum()); good=int(sum(rows&(base!=lab)))
            lo=float(beta.ppf(.1,good+1,n-good+1))
            out[dr,v]=(n,good,lo,n>=20 and lo>.5)
    return out
w=fit(y);yp=y.copy();yp[ev]=~yp[ev];assert fit(yp)==w
permit=np.array([v0>0 and w[int(k),min(int(v0),2)][3] for k,v0 in zip(base,votes)])
def stat(z):
    h=np.where(z,~base,base);l=y[ev];a=h[ev]
    return dict(n=int(ev.sum()),ba=float((a[l].mean()+(~a[~l]).mean())/2),
        fix=int(sum(ev&z&(base!=y))),harm=int(sum(ev&z&(base==y))))
out={k:stat(z) for k,z in (("TWIN",np.zeros_like(ev)),("union",votes>=1),("consensus",votes>=2),("select",permit),("oracle",(votes>=1)&(base!=y)))}
print(json.dumps(dict(train=int(train.sum()),out=out,cells={".".join(map(str,k)):v for k,v in w.items()}),sort_keys=True))
