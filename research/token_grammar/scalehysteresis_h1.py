"""H1-679: typed unresolved scale disagreement clauses."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="4b882dc6345379f9790b4eff6068512cc4280ae2"
def scales(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    b=np.round(cl-op,12); span=np.round(hi-lo,12)
    def sign(k,lag=0):
        pos=np.arange(7,17)-lag
        s=np.round(np.c_[np.zeros(len(b)),b.cumsum(1)][:,pos]-np.c_[np.zeros(len(b)),b.cumsum(1)][:,pos-k],12)
        h=np.round(np.c_[np.zeros(len(b)),span.cumsum(1)][:,pos]-np.c_[np.zeros(len(b)),span.cumsum(1)][:,pos-k],12)
        return np.where(abs(s)>.1*h,np.sign(s),0).astype(int)
    return sign(3),sign(5),sign(5,2)
def scan(a,b,kill_neutral=False):
    n,k=a.shape;at=np.full(n,-1);starts=np.zeros(n,int);cl=starts.copy();direction=cl.copy();dur=cl.copy()
    for i in range(k):
        x,y=a[:,i],b[:,i]
        opp=x*y==-1;agree=x*y==1
        finish=(at>=0)&((~opp) if kill_neutral else agree)
        dur+=np.where(finish,i-at+1,0);cl+=finish;direction+=np.where(finish&agree,x,0)
        at=np.where(finish,-1,at)
        open_=(at<0)&opp;starts+=open_;at=np.where(open_,i,at)
    return np.c_[starts/k,cl/k,direction/np.maximum(1,cl),dur/np.maximum(1,cl)/k,np.where(at>=0,k-at,0)/k]
def check():
    a=np.array([[1,0,-1,1]]);b=np.array([[-1,-1,-1,-1]])
    np.testing.assert_equal(scan(a,b)[0],[.5,.25,-1,.75,.25])
    np.testing.assert_equal(scan(a,b,True)[0],[.5,.25,0,.5,.25])
    assert scan(a[:,:2],b[:,:2])[0,-1]==1
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(scales(f),scales(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);a,b,c=scales(x)
    f=np.c_[*((v==k).mean(1) for v in (a,b) for k in (-1,0,1)),(a*b==-1).mean(1)]
    cross,instant,lag=scan(a,b),scan(a,b,True),scan(a,c)
    fs=dict(cross=np.c_[f,cross],neutral=np.c_[f,instant],lag=np.c_[f,lag],margins=f)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);te=ok&(mo==month)
        if train.sum()<720 or not te.any(): continue
        adj|=te
        for kn,v in fs.items():pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      opened=int((adj&(cross[:,0]>0)).sum()),opened_at_end=int((adj&(cross[:,-1]>0)).sum()),
      different_fields=int((adj&(cross!=instant).any(1)).sum()),changed_vs_neutral=int(((pred["cross"]>p)!=(pred["neutral"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
