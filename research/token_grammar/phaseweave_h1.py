"""H1-511: fixed three-against-five candle-accent polyrythm."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="62d132b0f82b2b41f113c4a2f2d21d3f82849937"
def phases(x,h=0):
    a=x[:,h::3].mean(1);b=x[:,h::5].mean(1)
    return np.c_[a,b,a*b]
def semantic(a):
    op,hi,lo,cl=np.moveaxis(a[:,1:],-1,0);b=np.round(cl-op,12)
    w=np.round(np.minimum(op,cl)-lo-(hi-np.maximum(op,cl)),12)
    s=np.sign(b);z=s*(abs(w)>abs(b))
    m=np.c_[s.mean(1),z.mean(1),s[:,-1],z[:,-1]]
    v=np.c_[phases(s),phases(z)];w=np.c_[phases(s,1),phases(z,1)]
    return m,v,w,abs(z)>0
def check():
    a=np.zeros((1,15));a[0,[0,3,6,9,12]]=1
    assert phases(a)[0,0]==1 and phases(a)[0,1]==1/3 and phases(a,1)[0,0]==0
    assert len(set(range(0,15,3))&set(range(0,15,5)))==1
    b=a.copy();b[0,[0,1]]=b[0,[1,0]]
    assert a.mean()==b.mean() and a[0,-1]==b[0,-1] and np.any(phases(a)!=phases(b))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-tr.H1);x[55,3]=9;y,b=source(t,x,o-tr.H1)
    assert a.all() and b.all()
    for u,v in zip(semantic(f),semantic(y)):np.testing.assert_equal(u,v)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-2*tr.H1);m,z,w,acc=semantic(a)
    obs=dict(cross=np.c_[m,z],shift=np.c_[m,w],additive=np.c_[m,z[:,[0,1,3,4]]],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      accent_rate=float(acc[adj].mean()),different_phase_words=int(np.any(z[adj]!=w[adj],axis=1).sum()),
      decisions_products_vs_additive=int(((pred["cross"]>p)!=(pred["additive"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
