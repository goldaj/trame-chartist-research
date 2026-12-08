"""Look up a causal suffix successor, not only its recency."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="a89e2e652d9eb26369abdac22783db6d43935cc4"
def features(x,width):
    match=x[:,:-2]==x[:,-1:]
    if width==2:
        match[:,0]=False
        match[:,1:]&=x[:,:-3]==x[:,-2:-1]
    match[:,-1]=False # final permissible occurrence end index 11; successor 12
    index=np.where(match,np.arange(match.shape[1]),-1).max(1)
    yes=index>=0
    age=np.where(yes,14-index,15)/15
    next_=np.where(yes,2*(x[np.arange(len(x)),index+1]>=2)-1,0)
    return np.c_[age,yes],next_
def margins(x):
    s=np.eye(4)[x]
    return np.c_[s.mean(1),s[:,-2],s[:,-1]]
def letters(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    return 2*(np.round(cl[:,1:]-op[:,1:],12)>0)+(np.diff(np.round(hi-lo,12),axis=1)>0)
def check():
    x=np.full((1,15),3);x[0,[0,9,10,11,13,14]]=[0,0,1,2,0,1];y=x.copy();y[:,[0,11]]=y[:,[11,0]]
    np.testing.assert_equal(margins(x),margins(y))
    a,b=features(x,2);c,d=features(y,2)
    np.testing.assert_equal(a,c);assert b[0]==1 and d[0]==-1
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]];f,a=source(t,x,o);x[56:,:4]*=10;g,b=source(t,x,o)
    assert a.all() and b.all();np.testing.assert_equal(letters(f),letters(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.H1);x=letters(x)
    w=np.c_[np.roll(x[:,:-2],3,axis=1),x[:,-2:]]
    m=margins(x);np.testing.assert_equal(m,margins(w))
    a,b=features(x,2);c,d=features(w,2);e,f=features(x,1)
    obs=dict(cross=np.c_[m,a,b],age=np.c_[m,a],mono=np.c_[m,e,f],rotate=np.c_[m,c,d],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==month)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for kn,v in obs.items(): pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      real_bigram_available=int(a[adj,1].sum()),rotation_bigram_available=int(c[adj,1].sum()),
      different_successors=int((b[adj]!=d[adj]).sum()),
      changed_vs_age=int(((pred["cross"]>p)!=(pred["age"]>p)).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
