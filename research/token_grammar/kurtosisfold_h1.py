"""H1-516: before/after dominance within paired bodies, fourth power vs linear."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="dbbd1fd5c0aa35a5cb186e5d7cfbf274cf097e73"
def pack(a):
    return np.c_[a[:,:4].mean(1),a[:,4:].mean(1),a[:,-1]]
def semantic(a):
    b=np.round(a[:,:,3]-a[:,:,0],12).reshape(-1,8,2)
    u,v=np.moveaxis(b,-1,0);s=np.sign(u+v)
    g=(abs(v)-abs(u))/np.maximum(abs(v)+abs(u),1e-14)
    z=np.sign(g)*abs(g)**4
    m=np.c_[s.mean(1),g.mean(1),z.mean(1),s[:,-1]]
    return m,pack(s*z),pack(s*np.roll(z,2,axis=1)),pack(s*g),g
def check():
    x=np.zeros((1,16,4));x[0,:,3]=[1,3,-3,-1,1,1,2,2,1,1,-1,-1,-2,-2,2,2]
    m,y,z,u,g=semantic(x)
    w=x.copy();w[0,[0,1,2,3],3]=[-1,-3,3,1]
    n,a,_,_,_=semantic(w)
    np.testing.assert_equal(m,n);assert np.any(y!=a)
    for h,k in zip(semantic(x*8),semantic(x)):np.testing.assert_equal(h,k)
    assert not np.any(semantic(np.zeros_like(x))[1])
    t=np.arange(80)*tr.H1;q=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    x,a=source(t,q,o-tr.H1);q[55,3]=9;y,b=source(t,q,o-tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(semantic(x),semantic(y))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-2*tr.H1);m,z,w,l,g=semantic(a)
    obs=dict(cross=np.c_[m,z],shift=np.c_[m,w],linear=np.c_[m,l],margins=m)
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
      extreme_imbalance=float((abs(g[adj])>.75).mean()),different_phase_words=int(np.any(z[adj]!=w[adj],axis=1).sum()),
      decisions_power_vs_linear=int(((pred["cross"]>p)!=(pred["linear"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
