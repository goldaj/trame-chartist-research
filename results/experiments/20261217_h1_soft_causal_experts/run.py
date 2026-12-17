import numpy as np
from pathlib import Path
import hashlib,sys,json
from scipy.special import softmax
path=Path(sys.argv[1])
assert hashlib.sha256(path.read_bytes()).hexdigest()=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(path,allow_pickle=False) as z:
    t,y,prior=[z[k] for k in ("t","y","prior")]
    roster=["cut","min15","only_shape","whole"]
    p=np.column_stack([z[k] for k in roster])
at=lambda yr:int(np.datetime64(f"{yr}-01-01","s").astype(int))
assert t.max()<at(2022) and (np.diff(t)>=3600).all()
assert np.isfinite(p).all() and (p>=0).all() and (p<=1).all()
tr=t<at(2020); mon=~tr
assert mon.sum()==17520 and (t[tr]<=t[mon][0]-3600).all()
loss=(p-y[:,None])**2
def route(half):
    s=np.zeros(len(roster)); mass=0.; j=0; last=int(t[0])-3600
    out=np.empty(mon.sum()); wsum=np.zeros(len(roster))
    for k,i in enumerate(np.flatnonzero(mon)):
        o=int(t[i])-3600
        lam=2.**(-(o-last)/(half*3600));s*=lam;mass*=lam
        while j<i and t[j]<=o:
            decay=2.**(-(o-int(t[j]))/(half*3600))
            mass+=decay;s+=decay*loss[j];j+=1
        assert j<i+1 and (j==0 or t[j-1]<=o)
        w=softmax(-30*s/max(1e-12,mass))
        out[k]=p[i]@w;wsum+=w
        last=o
    return out, (wsum/len(out)).tolist()
v,w=route(48)
v2,w2=route(14*24)
fixed=softmax(-30*loss[tr].mean(0))
p0=p[mon,0];prior=prior[mon];y=y[mon];t=t[mon]
allp={"CUT":p0,"equal":p[mon].mean(1),"fixed":p[mon]@fixed,"online_48h":v,"online_14d":v2}
ref=p0>prior
def ba(p,q):
    return float((p[q].mean()+(~p[~q]).mean())/2)
_,idx=np.unique(t//86400,return_inverse=True)
weights=np.where(y,.5/y.sum(),.5/(~y).sum())
rng=np.random.default_rng(172046)
draw=rng.integers(0,max(idx)+1,size=(1000,max(idx)+1))
def metrics(prob):
    p=prob>prior
    change=p!=ref
    correct=p==y
    delta=correct.astype(int)-(ref==y)
    cell=np.stack([np.bincount(idx,weights=delta*(y==cls),minlength=max(idx)+1) for cls in (True,False)])
    den=np.stack([np.bincount(idx,weights=(y==cls),minlength=max(idx)+1) for cls in (True,False)])
    ci=np.quantile((cell[:,draw].sum(-1)/den[:,draw].sum(-1)).mean(0),[.025,.975])
    return dict(ba=ba(p,y),versus_cut=float(np.dot(weights,delta)),
        brier=float(np.mean((prob-y)**2)),ci=list(map(float,ci)), changes=int(change.sum()),
        repairs=int((change&correct).sum()),harms=int((change&~correct).sum()),
        annual=[ba(p[t<at(2021)],y[t<at(2021)]),ba(p[t>=at(2021)],y[t>=at(2021)])])
primary={k:metrics(v) for k,v in allp.items()}
ref=allp["equal"]>prior
diagnostic={k:metrics(allp[k]) for k in ("online_48h","online_14d")}
for item in diagnostic.values():
    item["versus_equal"]=item.pop("versus_cut")
print(json.dumps(dict(train=int(tr.sum()),monitor=int(mon.sum()),roster=roster,
                        weights=dict(fixed=fixed.tolist(),online_48h=w,online_14d=w2),
                        rows=primary, matched_equal_diagnostic=diagnostic),indent=2))
