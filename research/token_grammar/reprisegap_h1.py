"""H1-618: distinguish apparent cancellation from actual endpoint recrossing."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="9d2f9a58982e6de750223b3071a0e83d1c3bd6a8"
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    b=np.round(cl-op,12).reshape(-1,8,2);a,c=b[:,:,0],b[:,:,1]
    ge=a*c<0
    q=np.round(cl[:,1::2]-op[:,::2],12)
    z=ge&(abs(c)>=abs(a));v=ge&(q*a<=0)
    s=np.sign(np.round(a+c,12));net=np.sign(q)
    d=v.astype(int)-z.astype(int)
    # Adding v-adjacency to the base would disclose timing to both arms.
    # Treat differences of adjacent-return indicators as separate timed events.
    ap=(z[:,:-1]&z[:,1:]);ac=(v[:,:-1]&v[:,1:])
    e=ac.astype(int)-ap.astype(int)
    def fingerprint(w,l):
        return np.c_[(w>0).mean(1),(w<0).mean(1),l.mean(1),(w*net).mean(1)]
    m=np.c_[s,net,z.mean(1),ap.mean(1)]
    # Retain exact counts; rotate event atoms, including for the pairing witness.
    return m, fingerprint(d,e),fingerprint(np.roll(d,1,1),np.roll(e,1,1)),d,e
def check():
    x=np.zeros((2,16,4));x[0,0,[0,3]]=[0,2];x[0,1,[0,3]]=[4,1]
    x[1,0,[0,3]]=[0,2];x[1,1,[0,3]]=[.5,-.5]
    assert encode(x)[3][:,0].tolist()==[-1,1]
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-tr.H1;f,a=source(t,x,o);x[55:,:4]*=10;g,b=source(t,x,o)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);m,f,r,d,e=encode(x)
    obs=dict(cross=np.c_[m,f],rotation=np.c_[m,r],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);te=ok&(mo==month)
        if train.sum()<720 or not te.any(): continue
        adj|=te
        for kn,v in obs.items():pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      gained_events=int((d[adj]>0).sum()),lost_events=int((d[adj]<0).sum()),
      origins_with_disagreement=int((d[adj]!=0).any(1).sum()),
      different_words=int((f[adj]!=r[adj]).any(1).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotation"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
