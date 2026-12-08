"""Finite affine grammar, only the irreducible chronological offset is decoded."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="97b7dfa89b787d004fcad0094adf4d2bac803aac"
def fold(x):
    a=np.array([1,1,2,4]);b=np.array([1,-1,0,0])
    slope=np.ones(len(x),int);offset=np.zeros(len(x),int)
    for z in x.T:
        slope=slope*a[z]%7
        offset=(offset*a[z]+b[z])%7
    return slope,offset
def encode(x):
    op,hi,lo,cl=np.round(x[:,:,:4],12).transpose(2,0,1)
    body=np.round(cl-op,12);wick=np.round(hi-lo-abs(body),12)
    z=np.where(wick>abs(body),np.where(body>0,2,3),np.where(body>0,0,1))
    v=np.c_[z[:,:1],z[:,1:-1][:,::-1],z[:,-1]]
    hist=np.eye(4)[z].mean(1)
    np.testing.assert_equal(hist,np.eye(4)[v].mean(1))
    q,s=fold(z);r,t=fold(v)
    np.testing.assert_equal(q,r)
    count=(16*hist).astype(int);np.testing.assert_equal(q,np.take([1,2,4],(count[:,2]+2*count[:,3])%3))
    return np.c_[hist,np.eye(4)[z[:,-1]]],s,t
def check():
    a,b=fold(np.array([[0,2],[2,0]]))
    assert a.tolist()==[2,2] and b.tolist()==[2,1]
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-tr.H1;f,a=source(t,x,o);x[55:,:4]*=10;g,b=source(t,x,o)
    assert a.all() and b.all();np.testing.assert_equal(encode(f),encode(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);m,s,r=encode(x)
    obs=dict(cross=np.c_[m,np.eye(7)[s]],mirror=np.c_[m,np.eye(7)[r]],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);te=ok&(mo==month)
        if train.sum()<720 or not te.any(): continue
        adj|=te
        for kn,v in obs.items(): pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      different_offsets=int((s[adj]!=r[adj]).sum()),offset_counts=np.bincount(s[adj],minlength=7).tolist(),
      changed_vs_mirror=int(((pred["cross"]>p)!=(pred["mirror"]>p)).sum()),
      changed_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    run(Path(sys.argv[1]))
