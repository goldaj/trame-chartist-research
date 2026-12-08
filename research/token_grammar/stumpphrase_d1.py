"""D1-645: factorial order and boosted decision stumps."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="46cfd1e8460e7d3e6fb8a14b243dd71c0e38e7b9"
def encode(x):
    return x.reshape(-1,2,4,4).mean(3).reshape(-1,8)
def cached(x):
    fits=[]
    for j in range(x.shape[1]):
        for a in np.unique(np.quantile(x[:,j],[.25,.5,.75])):
            k=x[:,j]<=a
            if min(k.sum(),(~k).sum())>=24:
                fits.append((j,a,k))
    return fits
def learn(x,r,nsteps=4):
    p=cached(x);r=r.copy();f=[]
    for _ in range(nsteps):
        if not p:break
        best=float("inf")
        for j,a,k in p:
            left=r[k].mean();right=r[~k].mean()
            v=np.where(k,left,right);loss=np.square(r-v).sum()
            if loss<best:
                best=loss;candidate=(j,float(a),float(left*.10),float(right*.10));step=v*.10
        f.append(candidate);r-=step
    return f
def score(x,f):
    p=np.zeros(len(x))
    for j,a,l,h in f:p+=np.where(x[:,j]<=a,l,h)
    return p
def check():
    a=np.r_[np.zeros((30,1)),np.ones((30,1))];r=np.r_[-np.ones(30),np.ones(30)]
    f=learn(a,r);assert len(f)==4 and f[0]==(0,0.,-.1,.1)
    np.testing.assert_array_less(score(a,f)[:30],score(a,f)[30:])
    x=np.arange(32).reshape(1,2,16);np.testing.assert_equal(encode(x)[0,:4],[1.5,5.5,9.5,13.5])
    z=np.r_[a,[[10]]];y=np.r_[r,10];assert learn(z[:-1],y[:-1])==f
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    x,ok=source(ht,hx,end);w=word(x);f=encode(w);g=encode(np.sort(w,axis=2));keys=("cross","sorted_boost","ordered_ridge","sorted_ridge");nsteps={k:[] for k in ("cross","sorted_boost")}
    pred={k:q.copy() for k in ("base",*keys)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kb,kr,v in (("cross","ordered_ridge",f),("sorted_boost","sorted_ridge",g)):
            model=learn(v[train],y[train]-q[train])
            nsteps[kb].append(len(model))
            pred[kb][ev]=np.clip(q[ev]+score(v[ev],model),0,1)
            pred[kr][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
            stages={k:[min(v),max(v)] for k,v in nsteps.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

