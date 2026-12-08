"""D1-539: first exit fixes the prefix; read the suffix in its own clock."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="5cfbb57aa6358ebc1931c0994cd9fa87ced568e3"
def boundary(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    top=hi[:,:4].max(1);down=lo[:,:4].min(1)
    z=np.sign(np.maximum(np.round(cl[:,4:12]-top[:,None],12),0)+np.minimum(np.round(cl[:,4:12]-down[:,None],12),0))
    j=np.argmax(z!=0,1)
    s=z[np.arange(len(x)),j]
    return np.where(s!=0,j+5,16),s
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1);b=np.round(cl-op,12)
    start,s=boundary(x)
    n=16-start
    def desc(a,k):
        win=(a[:,None]<=np.arange(16))&(np.arange(16)<k[:,None])
        v=b*win
        return np.c_[v.sum(1)/np.maximum(abs(v).sum(1),1e-14),
          np.where(win.any(1),np.sign(b[np.arange(len(b)),k-1]),0),
          ((v*s[:,None])<0).sum(1)/np.maximum(1,win.sum(1))]
    full=np.full(len(x),16);older=full-4
    m=np.c_[np.sign(b.reshape(-1,4,4).sum(2)),s!=0,s,n/16]
    return m,desc(start,full),desc(start-4,older),desc(np.where(s!=0,12,16),full)
def check():
    x=np.zeros((2,16,4));x[:,:,1]=1;x[:,:,2]=-1
    x[0,4,3]=2;x[1,8,3]=2
    j,s=boundary(x);assert j.tolist()==[5,9] and s.tolist()==[1,1]
    y=x.copy();y[0,5:,3]=-5;y[1,9:,3]=4;np.testing.assert_equal(boundary(x),boundary(y))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]];f,a=source(t,x,o-2*tr.H1);x[54:,:4]*=10;g,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    m,seq,shift,r=encode(x)
    obs=dict(cross=np.c_[m,seq],rotate=np.c_[m,shift],margins=m,fixed=np.c_[m,r])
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
      origins_with_break=int((m[adj,4]>0).sum()),different_words=int((seq[adj]!=shift[adj]).any(1).sum()),
      changed_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
