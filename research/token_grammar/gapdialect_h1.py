"""H1-624: preceding clause selects body or gap alphabet."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="249d8dcd66291eb610afe6c9da6c9d8746a35872"
def type_of(s):
    return 2*((s[:,1:]*s[:,:-1])<0).sum(1)>=s.shape[1]-1
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    b=np.sign(np.round(cl-op,12));g=np.sign(np.round(op[:,8:]-cl[:,7:15],12))
    h=type_of(b[:,:8]);k=type_of(b[:,:4])
    a=b[:,8:].reshape(-1,4,2).mean(2);z=g.reshape(-1,4,2).mean(2)
    return np.c_[h,k,a,z],np.where(h[:,None],z,a),np.where(k[:,None],z,a),a,z
def check():
    s=np.array([[1,-1]*4,[1]*4+[-1]*4])
    assert (s.sum(1)==0).all() and type_of(s).tolist()==[True,False]
    x=np.zeros((2,16,4));x[:,:8,3]=s;x[:,8:,3]=1
    m,f,r,a,b=encode(x);x[:,8:,3]*=-5
    k,z,w,c,d=encode(x)
    np.testing.assert_equal(m[:,:2],k[:,:2]);assert (c!=a).all()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-tr.H1;f,a=source(t,x,o);x[55:,:4]*=10;g,b=source(t,x,o)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);m,f,r,a,z=encode(x)
    obs=dict(cross=np.c_[m,f],rotation=np.c_[m,r],margins=m,bodies=np.c_[m[:,0],a],gaps=np.c_[m[:,0],z])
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
      origins_selecting_gap=int(m[adj,0].sum()),origins_disagreeing_selection=int((m[adj,0]!=m[adj,1]).sum()),
      different_words=int((f[adj]!=r[adj]).any(1).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotation"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
