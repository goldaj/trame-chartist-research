"""D1-548: intrabar excursion opens a provisional type, then expires or confirms."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="55e03a1e3ed53bd9e76ea1c253bf25af232e4c48"
def events(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    h=hi[:,:4].max(1,keepdims=True);l=lo[:,:4].min(1,keepdims=True)
    hh=hi[:,4:]>h;ll=lo[:,4:]<l
    inclose=(cl[:,4:]>=l)&(cl[:,4:]<=h)
    z=(hh.astype(int)-ll.astype(int))*inclose
    return z,~hh&~ll
def encode(x):
    z,inbar=events(x)
    s=np.sign(np.round(x[:,3::4,3]-x[:,::4,0],12))
    true=z[:,:-1]*inbar[:,1:]
    witness=z[:,:-1]*np.roll(inbar[:,1:],1,1)
    def marks(g):
        i=np.where(g!=0,np.arange(g.shape[1]),-1).max(1)
        last=np.where(i>=0,g[np.arange(len(g)),np.maximum(i,0)],0)
        return np.c_[(g!=0).mean(1),g.mean(1),last]
    m=np.c_[s,(z!=0).mean(1),z.mean(1),inbar.mean(1)]
    return m,marks(true),marks(witness),z,true
def check():
    x=np.zeros((2,16,4));x[:,:,1]=1;x[:,:,2]=-1
    x[0,4,1]=2;x[0,6,1]=2;x[0,6,3]=2
    x[1,4,1]=2;x[1,5,1]=2;x[1,5,3]=2
    m,f,g,z,a=encode(x)
    np.testing.assert_equal(m[0,4:],m[1,4:])
    assert a[0,0]!=0 and a[1,0]==0
    x[0,6:,1]=100
    assert encode(x)[-1][0,0]==a[0,0]
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]];f,a=source(t,x,o-2*tr.H1);x[54:,:4]*=10;g,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    m,seq,shift,opened,closed=encode(x)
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
      openings=int((opened[adj]!=0).sum()),closed=int((closed[adj]!=0).sum()),pending=int((opened[adj,-1]!=0).sum()),
      different_words=int((seq[adj]!=shift[adj]).any(1).sum()),
      changed_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
