"""D1-589: reciprocal analog filter on eight fixed candle ratios."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="ffca334078bdc56cedb2ee29d4d0a0bbcb35b09f"
def word(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    span=np.round(hi-lo,12)
    w=np.round(hi-np.maximum(op,cl)-np.minimum(op,cl)+lo,12)
    b=np.round(cl-op,12)
    values=[np.divide(v,span,out=np.zeros_like(v),where=span>0) for v in (b,w)]
    return np.concatenate([r.reshape(-1,4,4).mean(2) for r in values],1)
def distances(s):
    z=(s*s).sum(1)
    return np.maximum(0,np.round(z[:,None]+z[None,:]-2*(s@s.T),12))
def train_radius(m,k):
    di=m.copy()
    np.fill_diagonal(di,np.inf)
    return np.partition(di,k-1,axis=1)[:,k-1]
def select(d,k,rl):
    chosen=np.argsort(d,kind="stable",axis=1)[:,:k]
    ds=np.take_along_axis(d,chosen,axis=1)
    return chosen,ds<=rl[chosen]
def check():
    s=np.array([[0.],[0.],[0.],[100.]])
    d=distances(s)
    r=train_radius(d,2)
    np.testing.assert_equal(r,[0.,0.,0.,10000.])
    c,ok=select(np.array([[0.,0.,0.,10000.],[1,1,1,9801]]),3,r)
    np.testing.assert_equal(c,[[0,1,2],[0,1,2]])
    np.testing.assert_equal(ok,[[True,True,True],[False,False,False]])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(word(f),word(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1);f=word(x);d=distances(f)
    names=("cross","perm","vanilla")
    pred={k:q.copy() for k in ("base","ridge",*names)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    count={k:0 for k in names};fallback={k:0 for k in names}
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==month)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        rad=train_radius(d[np.ix_(train,train)],16);dist=d[np.ix_(ev,train)]
        ix,a=select(dist,16,rad);i2,b=select(dist,16,np.roll(rad,37));np.testing.assert_equal(ix,i2)
        r=(y-q)[train][ix]
        for k,m in (("cross",a),("perm",b),("vanilla",np.ones_like(a))):
            n=m.sum(1);count[k]+=int(n.sum());fallback[k]+=int((n==0).sum())
            pred[k][ev]=np.clip(q[ev]+.5*(r*m).sum(1)/(n+1),0,1)
        pred["ridge"][ev]=tr.fit(f,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      accepted=count,fallback=fallback,changed_vs_vanilla=int(((pred["cross"]>p)!=(pred["vanilla"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
