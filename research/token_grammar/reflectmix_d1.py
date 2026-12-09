"""D1-699: weight virtual mirror examples without duplicating dates."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.typedstack_d1 import word
from research.token_grammar.wickchoir import read,summary,bars
PROTOCOL="e870d0b88e82d5654d41eabb4e885206d2286971"
def daily_window(t,h,org):
    w=org[:,None]-np.arange(15,-1,-1)*tr.DAY
    i=np.minimum(np.searchsorted(t,w),len(t)-1)
    return np.log(h[i,:4]),(t[i]==w).all(1)
def fields(w):
    g=w.reshape(-1,2,4,4)
    return np.c_[g.mean(3).reshape(-1,8),abs(g).mean(3).reshape(-1,8),
                 (g[:,0]*g[:,1]).mean(2)]
def solver(x,e,weights):
    p=weights/weights.sum();m=p@x
    a=x-m;s=np.maximum(1.,np.sqrt(p@(a*a)))
    u=a/s
    f=np.linalg.solve((u.T*p)@u+.1*np.eye(u.shape[1]),u.T@(p*e))
    return m,s,f
def aug(x,z,e,portion,sign):
    n=len(x);w=np.r_[np.full(n,1.-portion),np.full(n,portion)]
    return solver(np.r_[x,z],np.r_[e,sign*e],w)
def check():
    w=np.arange(128).reshape(-1,2,16)%3-1
    x,z=fields(w),fields(-w)
    np.testing.assert_equal(x[:,:8],-z[:,:8]);np.testing.assert_equal(x[:,8:],z[:,8:])
    e=np.array([.1,.4,-.9,.2]);n=len(e)
    _,_,f=aug(x,z,e,.5,-1)
    np.testing.assert_allclose(f[8:],0,atol=1e-14)
    for a,b in zip(solver(x,e,np.ones(n)),aug(x,x,e,.5,1)):np.testing.assert_allclose(a,b,atol=1e-14)
    t=np.arange(80)*tr.DAY;o=t[[55]];x=np.tile([10.,14.,8.,12.,1.],(80,1))
    w,a=daily_window(t,x,o);x[56:,:4]*=10;v,b=daily_window(t,x,o)
    assert a.all() and b.all();np.testing.assert_equal(fields(word(v)),fields(word(w)))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);dt,dx=bars(ht,hx,tr.DAY,tr.H1);end=t-tr.DAY
    x,ok=daily_window(dt,dx,end);w=word(x);x,z=fields(w),fields(-w)
    pred={k:q.copy() for k in ("base","cross","partial","natural","duplicate","placebo")};adj=np.zeros(len(t),bool);mo=tr.month(t)
    max_dup_diff=0.;peak_even=0.
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        a,b,err=x[train],z[train],y[train]-q[train]
        fit=dict(cross=aug(a,b,err,.5,-1),partial=aug(a,b,err,1/3,-1),
            natural=solver(a,err,np.ones(len(a))),duplicate=aug(a,a,err,.5,1),
            placebo=aug(a,b,err,.5,1))
        peak_even=max(peak_even,float(abs(fit["cross"][2][8:]).max()))
        for kn,(m,s,f) in fit.items():pred[kn][ev]=np.clip(q[ev]+.5*((x[ev]-m)/s)@f,0,1)
        np.testing.assert_allclose(pred["natural"][ev],tr.fit(x,q,y,train,ev),atol=1e-13)
        max_dup_diff=max(max_dup_diff,float(np.max(abs(pred["natural"][ev]-pred["duplicate"][ev]))))
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      max_duplicate_diff=max_dup_diff,max_even_coefficient=peak_even,
      changed_vs_cross={k:int(np.sum((w>p)!=(pred['cross']>p))) for k,w in pred.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


