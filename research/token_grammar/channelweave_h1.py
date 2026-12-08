"""Causal channel switch controlled by the previously emitted tokens."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.loopnest_h1 import check as check_source
from research.token_grammar.recallglyph_h1 import source
PROTOCOL="124f536e146693da5632ed75bb637ba0e4eb2269"
SEED=20261208
N=16

def tokens(b,w,mode):
    n,k=b.shape
    x=np.zeros_like(b);use=np.zeros_like(b,dtype=bool)
    for j in range(k):
        if mode=="fixed":
            use[:,j]=(j%2)==1
        elif j>=2:
            past=x if mode=="feedback" else b
            use[:,j]=(past[:,j-1]==past[:,j-2])&(past[:,j-1]!=0)
        x[:,j]=np.where(use[:,j],w[:,j],b[:,j])
    return x,use

def feature(b,w,mode):
    x,use=tokens(b,w,mode)
    last=np.ones(len(x),int)
    for j in range(1,x.shape[1]):last=np.where(x[:,j]==x[:,j-1],last+1,1)
    return np.c_[use.mean(1),(x>0).mean(1),(x<0).mean(1),
                 (x[:,1:]==x[:,:-1]).mean(1),last/16,x[:,-1],x[:,-2]],use,x

def check():
    check_source()
    b=np.array([[1,1,1,-1,1]]);w=np.array([[-1,-1,-1,-1,-1]])
    x,u=tokens(b,w,"feedback")
    np.testing.assert_equal(x,[[1,1,-1,-1,-1]])
    np.testing.assert_equal(u,[[False,False,True,False,True]])
    np.testing.assert_equal(tokens(b[:,:3],w[:,:3],"feedback")[0],x[:,:3])
    t=np.arange(75)*tr.H1;x=np.tile([10.,14.,9.,11.,1.],(75,1));o=t[[55]]
    f=source(t,x,o);x[56:,:4]*=10
    for v,z in zip(f,source(t,x*2,o)):np.testing.assert_equal(v,z)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);b,w,ok=source(ht,hx,t-tr.H1)
    x,h,k=feature(b,w,"feedback")
    f,g,l=feature(b,w,"fixed")
    z,j,n=feature(b,w,"body_gate")
    m=np.c_[b.mean(1),w.mean(1),b[:,-1],w[:,-1]]
    obs=dict(cross=np.c_[m,x],fixed=np.c_[m,f],body_gate=np.c_[m,z],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for kn,v in obs.items(): pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      wick_channel_pct={kn:float(100*v[adj].mean()) for kn,v in
                       (("feedback",h),("fixed",g),("body_gate",j))},
      terminal_sign_changed_vs_body_gate_pct=float(100*(k[adj,-1]!=n[adj,-1]).mean()),
      window_any_sign_changed_vs_body_gate_pct=float(100*(k[adj]!=n[adj]).any(1).mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
