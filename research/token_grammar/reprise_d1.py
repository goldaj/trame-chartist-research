"""D1-532: syntax of recrossings within fixed two-hour clauses."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="5d0c8c1e5ce1321b6c79c89099c2e00542b3a2bf"
def encode(b):
    v=np.round(b,12).reshape(-1,8,2)
    a,c=v[:,:,0],v[:,:,1]
    s=np.sign(np.round(a+c,12))
    r=(a*c<0)&(abs(c)>=abs(a))
    w=np.roll(r,1,axis=1)
    def syntax(z):
        ij=z[:,:-1]&z[:,1:]
        idx=np.arange(8)[None,:]
        first=np.where(z,idx,8).min(1)
        last=np.where(z,idx,-1).max(1)
        gap=np.maximum(last-first,0)/7
        return np.c_[ij.mean(1), gap,
                     (z[:,:-1]*s[:,1:]).mean(1),
                     (z[:,:-1]*s[:,:-1]*s[:,1:]).mean(1)]
    m=np.c_[s,r.mean(1)]
    return m,syntax(r),syntax(w),r
def check():
    x=np.array([[-2,1.]*8]*2)
    x[0,:4]=[1,-2,1,-2]
    x[1,[0,1,4,5]]=[1,-2,1,-2]
    m,z,w,r=encode(x)
    np.testing.assert_equal(m[0],m[1]);assert z[0,0]>z[1,0] and r[0].sum()==r[1].sum()==2
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]];f,a=source(t,x,o-2*tr.H1);x[54:,:4]*=10;g,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all()
    for i,j in zip(encode(f[:,:,3]-f[:,:,0]),encode(g[:,:,3]-g[:,:,0])):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    m,seq,shift,r=encode(x[:,:,3]-x[:,:,0])
    obs=dict(cross=np.c_[m,seq],rotate=np.c_[m,shift],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==month)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in obs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      at_least_one_return=int(r[adj].any(1).sum()),different_words=int((seq[adj]!=shift[adj]).any(1).sum()),
      changed_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
