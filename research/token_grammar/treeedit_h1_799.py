"""H1-799: dynamic-programming costs for latent signs on a candle tree."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.signedloop_h1_791 import axes,check as check_axes
from research.token_grammar.wickchoir import read,summary
PROTOCOL="fcbeca36ba1c8cbbce1ae9a62f3cf168d138ff23"
def costs(a,penalty):
    n,w,c=a.shape
    obs=lambda a:np.stack(((a>1e-12).sum(2),(a< -1e-12).sum(2)),2)
    d=obs(a)
    while w>1:
        d=np.minimum(d,d[:,:,::-1]+penalty).reshape(n,w//2,2,2).sum(2)
        a=a.reshape(n,w//2,2,c).sum(2)
        d+=obs(a);w//=2
    return d[:,0,:]
def fields(v):
    c=costs(v,2); s=costs(v[:,:,:1],1)+costs(v[:,:,1:],1)
    assert np.all(c>=s)
    u=costs(np.stack((v[:,:,0],np.roll(v[:,:,1],3,axis=1)),2),2)
    return c,s,u
def desc(k):
    return np.c_[(k[:,0]-k[:,1])/62,k.min(1)/62]
def check():
    check_axes()
    a=np.stack((np.ones(16),-np.ones(16)),1)[None]
    c,s,_=fields(a)
    np.testing.assert_equal(c,[[31,31]])
    np.testing.assert_equal(s,[[3,3]])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(len(t),1));o=t[[60]]
    a,ok=source(t,x,o);x[61:,:4]*=10
    b,g=source(t,x*9,o)
    assert ok.all() and g.all()
    np.testing.assert_equal(fields(axes(a).reshape(-1,16,2)),fields(axes(b).reshape(-1,16,2)))
def run(out):
    check();root=Path(".");folder=root/"input"
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(root,54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-3*tr.H1)
    v=axes(a).reshape(-1,16,2);c,s,u=fields(v)
    m=np.c_[v.mean(1),abs(v).mean(1),v[:,-1]]
    mats=dict(cross=np.c_[m,desc(c)],separate=np.c_[m,desc(s)],rotated=np.c_[m,desc(u)],margins=m)
    pred={k:q.copy() for k in ("base",*mats)};mo=tr.month(t);adj=np.zeros(len(t),bool)
    for h in np.unique(mo):
        start=int(h.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==h)
        if train.sum()<720 or not ev.any():continue
        assert t[train].max()<t[ev].min()
        adj|=ev
        for k,r in mats.items():pred[k][ev]=tr.fit(r,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      strict_cost_of_sharing=int(np.sum(ok&(c.min(1)>s.min(1)))),
      different_root_choice=int(np.sum(ok&(np.sign(c[:,0]-c[:,1])!=np.sign(s[:,0]-s[:,1])))),
      ties={k:int(np.sum(ok&(v[:,0]==v[:,1]))) for k,v in (("joint",c),("separate",s),("rotated",u))},
      repairs_harms={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()},
      changed_vs_cross={k:int(np.sum((v>p)!=(pred["cross"]>p))) for k,v in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
