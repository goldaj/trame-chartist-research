"""D1-443: majority cycles between four past chunks."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="f188c93ee0787cc20e4b45d6dd037469a47922fa"
from itertools import combinations
def judge(x):
    v=np.round(x,12)
    p=(v[:,:,None,:]>v[:,None,:,:]).sum(3)>=2
    z=p.astype(int)-p.transpose(0,2,1)
    terms=[]
    for a,b,c in combinations(range(4),3):
        q=np.stack([z[:,a,b],z[:,b,c],z[:,c,a]],axis=1)
        terms.append((q==1).all(1).astype(int)-(q==-1).all(1))
    v=np.stack(terms,axis=1);ii,jj=np.triu_indices(4,1)
    edges=z[:,ii,jj]
    return np.c_[abs(v).mean(1),v.mean(1),abs(v[:,1:]).mean(1)],np.c_[edges.mean(1),z[:,3,:3].mean(1),(edges==0).mean(1)]
def fit_token(a):
    op,hi,lo,cl=np.moveaxis(a,-1,0);d=np.maximum(hi-lo,1e-14)
    b=(cl-op)/d;w=(np.minimum(op,cl)-lo-(hi-np.maximum(op,cl)))/d
    u=np.stack([b,w,np.sign(np.round(cl-op,12))],axis=2).reshape(-1,4,4,3).mean(2)
    v=u.copy();v[:,:,2]=np.roll(v[:,:,2],1,axis=1)
    z,l=judge(u);q,_=judge(v)
    return np.c_[u.mean(1),u[:,-1]],z,q,l
def check():
    x=np.array([[[3,1,2],[2,3,1],[1,2,3],[0,0,0]]])
    z,_=judge(x)
    np.testing.assert_equal(z,[[.25,.25,0]])
    assert not judge(np.repeat(x[:,:,:1],3,axis=2))[0].any()
    assert judge(np.zeros_like(x))[1][0,-1]==1
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w,l=fit_token(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],pairs=np.c_[m,l],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      cycle_presence=int((z[adj,0]>0).sum()),rotate_presence=int((w[adj,0]>0).sum()),
      cycles_different=int(np.any(z[adj]!=w[adj],axis=1).sum()),
      decisions_vs_pairs=int(((pred["cross"]>p)!=(pred["pairs"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
