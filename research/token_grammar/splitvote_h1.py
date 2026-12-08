"""H1-526: relative edit alignment of two typed readings."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="9b986572a310d814da0066688244e34d90d2b9c9"
def distance(a,b):
    n=len(a)
    row=np.tile(np.arange(b.shape[1]+1),(n,1))
    for i in range(a.shape[1]):
        nxt=np.empty_like(row);nxt[:,0]=i+1
        for j in range(b.shape[1]):
            nxt[:,j+1]=np.minimum(np.minimum(nxt[:,j]+1,row[:,j+1]+1),row[:,j]+(a[:,i]!=b[:,j]))
        row=nxt
    return row[:,-1]
def align(a,b):
    same=a==b; run=np.zeros(len(a),int); longest=run.copy()
    for col in same.T:
        run=np.where(col,run+1,0);longest=np.maximum(run,longest)
    return np.c_[same.mean(1),(same*a).mean(1),longest/8,distance(a,b)/8]
def semantic(a):
    op,hi,lo,cl=np.moveaxis(a,-1,0);d=np.maximum(hi-lo,1e-14)
    def pair(z):return np.sign(np.round(z.reshape(-1,8,2).sum(2),12))
    body=pair((cl-op)/d);wick=pair((np.minimum(op,cl)-lo-(hi-np.maximum(op,cl)))/d)
    def margins(z):return np.c_[z.mean(1),(z==0).mean(1),z[:,-1]]
    m,n=margins(body),margins(wick)
    return m,n,align(body,wick),align(body,np.roll(wick,3,axis=1))
def check():
    a=np.array([[1,1,-1,1,1,-1,1,1]])
    assert distance(a,a)[0]==0 and distance(a,a[:,:-1])[0]==1
    assert distance(a[:,:-1],a)[0]==1 and distance(a,a*np.array([[1,1,1,1,1,1,1,-1]]))[0]==1
    b=np.roll(a,1,axis=1)
    assert a.mean()==b.mean() and a[0,-1]==b[0,-1] and np.any(align(a,a)!=align(a,b))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-tr.H1);x[55,3]=9;y,b=source(t,x,o-tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-2*tr.H1);m,n,z,w=semantic(a)
    common=np.c_[m,n]
    obs=dict(cross=np.c_[common,z],rotate=np.c_[common,w],margins=common,body=m,wick=n)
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
      alignment_change=int(np.any(z[adj]!=w[adj],axis=1).sum()),
      edit_change=int((z[adj,3]!=w[adj,3]).sum()),
      actual_mean_edit=float(z[adj,3].mean()),rotated_mean_edit=float(w[adj,3].mean()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
