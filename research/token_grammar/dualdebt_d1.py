from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="bb451c4ed83ac98214709595c23bfac56ecd5eb7"
def glyph(z,threshold,mode):
    n=len(z);p=np.cumsum(z,axis=1);ix=np.arange(1,9)
    b=(abs(p[:,:,0])>=threshold[:,0,None])&(ix>=3)
    if mode=="duo":hit=b&(abs(p[:,:,1])>=threshold[:,1,None])&(p[:,:,0]*p[:,:,1]<0)
    elif mode=="body":hit=b
    else:hit=np.broadcast_to(ix==4,(n,8))
    closed=hit.any(1);k=np.where(closed,hit.argmax(1)+1,8)
    prev=p[np.arange(n),k-1]
    return np.c_[k/8,closed,prev/k[:,None],(p[:,-1]-prev)/np.maximum(8-k[:,None],1)]
def encode(a):
    op,hi,lo,cl=a.transpose(2,0,1)
    w=np.round(hi-lo,12)
    z=np.stack([cl-op,hi-np.maximum(op,cl)-np.minimum(op,cl)+lo],axis=2)
    z=np.divide(np.round(z,12),w[:,:,None],out=np.zeros_like(z),where=w[:,:,None]>0)
    p,r=z[:,:8],z[:,8:]
    u=np.maximum(2*np.median(abs(p),axis=1),.25)
    return np.c_[r.mean(1),abs(r).mean(1)],glyph(r,u,"duo"),glyph(r,u,"body"),glyph(r,u,"fixed")
def fixture():
    x=np.tile([.5,-.4],(1,8,1));th=np.ones((1,2))
    assert glyph(x,th,"duo")[0,0]==3/8
    a=x.copy();a[:,3:]*=-5
    np.testing.assert_equal(glyph(x,th,"duo")[:,:4],glyph(a,th,"duo")[:,:4])
    a=x.copy();a[:,:,1]*=-1
    assert glyph(a,th,"duo")[0,1]==0 and glyph(a,th,"body")[0,1]==1
def check():
    fixture()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(encode(f),encode(y))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w,f=encode(a)
    obs=dict(cross=np.c_[m,z],body=np.c_[m,w],fixed=np.c_[m,f],margins=m)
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
      different_boundary_vs_body=int((z[adj,:2]!=w[adj,:2]).any(1).sum()),
      closed=int(z[adj,1].sum()),
      decisions_vs_body=int(((pred["cross"]>p)!=(pred["body"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
