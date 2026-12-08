"""H1-513: prefix-controlled change of grammar clock."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="a175be96d58825901111aedd5fa891798fa74da5"
def switch(s):
    return (s[:,1:]*s[:,:-1]<0).sum(1)>=4
def glyph(s):
    q=np.sign(s)
    return np.c_[q.mean(1),(q[:,1:]*q[:,:-1]<0).mean(1),q[:,-1],s.sum(1)/np.maximum(abs(s).sum(1),1e-14)]
def encode(a,b):
    s=np.round(a[:,:,3]-a[:,:,0],12);v=np.round(b[:,:,3]-b[:,:,0],12)
    f=s[:,8:];x=glyph(f);y=glyph(np.round(f.reshape(-1,4,2).sum(2),12))
    h=switch(s[:,:8]);k=switch(v[:,:8]);m=np.c_[h,x[:,3]]
    return m,np.where(h[:,None],y,x),np.where(k[:,None],y,x),x,y,h,k
def check():
    a=np.zeros((2,16,4));a[0,:8,3]=np.resize([-1,1],8);a[1,:8,3]=1
    a[:,8:,3]=np.resize([-1,1],8)
    m,x,_,f,g,h,_=encode(a,a)
    np.testing.assert_equal(h,[True,False]);np.testing.assert_equal(x[0],g[0]);np.testing.assert_equal(x[1],f[1])
    assert np.any(x[0]!=x[1])
    a[:,8:,3]=3;np.testing.assert_equal(encode(a,a)[5],h)
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-tr.H1);x[55,3]=8;y,b=source(t,x,o-tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-2*tr.H1);b,bk=source(ht,hx,t-26*tr.H1)
    ok&=bk;m,z,w,f,g,h,k=encode(a,b)
    obs=dict(cross=np.c_[m,z],lag=np.c_[m,w],one=np.c_[m,f],two=np.c_[m,g],margins=m)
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
      selects_two={key:int(v[adj].sum()) for key,v in (("current",h),("lag",k))},
      branch_disagreements=int((h[adj]!=k[adj]).sum()),different_words_vs_lag=int((z[adj]!=w[adj]).any(1).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
