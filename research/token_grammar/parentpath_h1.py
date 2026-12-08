"""Track the most recent bigger move as a non-revisable causal parent."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.loopnest_h1 import gather,check as check_source
PROTOCOL="1925a330e01d7cb5430d6cc25041dfb0b6e1201a"
SEED=20261208
N=16

def parents(r,largest=False):
    a=abs(r);n=a.shape[1];p=np.full(a.shape,-1);z=np.zeros(a.shape)
    rows=np.arange(len(a))
    for j in range(1,n):
        if largest:
            u=j-1-np.argmax(a[:,:j][:,::-1],axis=1)
            u=np.where(a[rows,u]>a[:,j],u,-1)
        else:
            u=np.where(a[:,:j]>a[:,j,None],np.arange(j),-1).max(1)
        p[:,j]=u
        z[:,j]=np.where(u>=0,1+z[rows,np.maximum(u,0)],0)
    return p,z

def token(r,largest=False):
    p,z=parents(r,largest)
    s=np.sign(r)
    agree=np.where(p>=0,s*np.take_along_axis(s,np.maximum(p,0),1),0)
    return np.c_[z.mean(1)/15,z[:,-1]/15,np.where(p[:,-1]<0,0,(15-p[:,-1])/15),
                 (p<0).mean(1),agree.mean(1),agree[:,-1]],p

def check():
    check_source()
    w=np.array([[8.,-6.,4.,-4.,2.]])
    p,d=parents(w);q,f=parents(w,True)
    np.testing.assert_equal(p,[[-1,0,1,1,3]])
    np.testing.assert_equal(d,[[0,1,2,2,3]])
    np.testing.assert_equal(q,[[-1,0,0,0,0]])
    np.testing.assert_equal(f,[[0,1,1,1,1]])
    np.testing.assert_equal(parents(w[:,:3])[0],p[:,:3])
    np.testing.assert_equal(parents(8*w)[0],p)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,ok=gather(ht,hx,t-tr.H1)
    ix=np.r_[np.random.default_rng(SEED).permutation(15),15]
    x,s=token(r);f,h=token(r,True);w,j=token(r[:,ix])
    den=np.maximum(np.median(abs(r),1),1e-14)
    m=np.c_[np.sign(r).mean(1),np.sign(r[:,-1]),np.clip(abs(r).mean(1)/den,0,4)/4]
    obs=dict(cross=np.c_[m,x],maximum=np.c_[m,f],shuffled=np.c_[m,w],margins=m)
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
      parents={k:dict(mean_depth=float(15*v[adj,0].mean()),roots_pct=float(100*v[adj,3].mean()),
        signed_agreement_mean=float(v[adj,4].mean()))
        for k,v in (("current",x),("maximum",f),("shuffled",w))},
      terminal_link_changed_vs_maximum_pct=float(100*(s[adj,-1]!=h[adj,-1]).mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
