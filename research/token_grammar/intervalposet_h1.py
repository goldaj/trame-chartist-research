"""Signed precedence of nonoverlapping ranges; H1-492."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="4876474771e080fe25c08f8360753f1165006bd7"
SEED=20261208
N=16
i,j=np.triu_indices(N,1)
near=j-i<=3
def pack(h,l):
    up=(h[:,:,None]<l[:,None,:])
    dn=(l[:,:,None]>h[:,None,:])
    s=up[:,i,j].astype(float)-dn[:,i,j].astype(float)
    up=np.triu(up,1)
    dn=np.triu(dn,1)
    chain=((up.sum(1)*up.sum(2))-(dn.sum(1)*dn.sum(2))).sum(1)/560
    return np.c_[s[:,near].mean(1),s[:,~near].mean(1),chain,(s==0).mean(1)]
def check():
    c=np.arange(16)[None,:]
    np.testing.assert_equal(pack(c,c),[[1,1,1,0]])
    np.testing.assert_equal(pack(c+16,c-16),[[0,0,0,1]])
    np.testing.assert_equal(pack(-c,-c),[[-1,-1,-1,0]])
    t=np.arange(75)*tr.H1;x=np.tile([10.,14.,9.,11.,1.],(75,1));o=t[[55]]
    f,a=source(t,x,o);x[56:,:4]*=10
    g,b=source(t,x,o);assert a.all() and b.all();np.testing.assert_equal(f,g)
def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.H1)
    op,hi,lo,cl=np.moveaxis(a,-1,0);r=cl-op
    z=np.clip(abs(r)/np.maximum(hi-lo,1e-14),0,1)
    m=np.c_[r.sum(1)/np.maximum(abs(r).sum(1),1e-14),np.sign(r[:,-1]),z.mean(1),z[:,-1]]
    ix=np.r_[np.random.default_rng(SEED).permutation(15),15]
    x=pack(hi,lo);f=pack(cl,cl);w=pack(hi[:,ix],lo[:,ix])
    obs=dict(cross=np.c_[m,x],closes=np.c_[m,f],shuffled=np.c_[m,w],margins=m)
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
      absent_edge_mean_pct={k:float(100*v[adj,3].mean()) for k,v in (("current",x),("closes",f),("shuffled",w))},
      window_diff_vs_shuffle_pct=float(100*np.any(abs(x[adj]-w[adj])>1e-10,axis=1).mean()),
      window_diff_vs_closes_pct=float(100*np.any(abs(x[adj]-f[adj])>1e-10,axis=1).mean()),
      permutation=ix.tolist(),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
