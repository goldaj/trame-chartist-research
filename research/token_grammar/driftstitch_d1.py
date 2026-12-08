"""D1-459: symbolic deviations from a trend known before the second half."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="ca85e387d3f4d947e682db6e92712a67e58dd410"
def glyph(r,offset,scale):
    z=np.round(r-offset[:,None],12);s=np.sign(z)
    return np.c_[s.mean(1),(s[:,:-1]*s[:,1:]<0).mean(1),np.tanh(z.mean(1)/scale),s[:,-1]]
def encode(a):
    s=np.round(np.diff(a[:,:,3],axis=1),12);p=s[:,:7]
    n=np.median(p,axis=1);d=np.maximum(abs(p-n[:,None]).mean(1),1e-14)
    b=[]
    for a,z in ((0,4),(4,8),(8,12),(12,15)):
        r=s[:,a:z];l=abs(r).sum(1)
        b.append(np.divide(r.sum(1),l,out=np.zeros(len(r)),where=l>0))
    return np.stack(b,axis=1),n,d,s[:,7:]
def check():
    a=np.ones((1,8));u=np.array([1.]);l=np.ones(1)
    assert np.sign(glyph(a,u,l)[0,0])==0 and glyph(a,2*u,l)[0,0]==-1
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);lag,lk=source(ht,hx,end-tr.DAY);ok&=lk
    m,n,d,u=encode(a);_,pn,_,_=encode(lag)
    z,w,f=glyph(u,n,d),glyph(u,pn,d),glyph(u,np.zeros(len(t)),d)
    obs=dict(cross=np.c_[m,z],lag=np.c_[m,w],zero=np.c_[m,f],margins=m)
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
      differing_terminal_vs_zero=int((z[adj,-1]!=f[adj,-1]).sum()),
      mean_shift=float(abs(z[adj,2]-f[adj,2]).mean()),
      decisions_vs_zero=int(((pred["cross"]>p)!=(pred["zero"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
