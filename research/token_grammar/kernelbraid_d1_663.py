"""D1-663: chronological product versus additive exact kernels."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="2782d6f32fea501e90a6fd175fb24f4b7f84a334"
def feature(x):
    g=word(x).reshape(-1,2,4,4)
    return np.c_[g.mean(3).reshape(-1,8),abs(g).mean(3).reshape(-1,8)]
def dist(a,b):
    return np.maximum((a*a).sum(1)[:,None]+(b*b).sum(1)[None,:]-2*a@b.T,0.)
def gram(u,v):
    a=dist(u,u);b=dist(v,u);p=a[a>1e-14]
    h=max(float(np.median(p)),1e-9) if p.size else 1.
    return np.exp(-a/h),np.exp(-b/h)
def center(a,b):
    m=a.mean(0);c=m.mean()
    aa=a-a.mean(1)[:,None]-m+c;bb=b-b.mean(1)[:,None]-m+c
    scale=max(np.diag(aa).mean(),1e-9)
    return aa/scale,bb/scale
def fit(a,b,r):
    u,v=center(a,b)
    return v@np.linalg.solve(u+.1*len(r)*np.eye(len(r)),r)
def arms(u,v,history,ev,r):
    a,b=gram(u[history],u[ev]);c,d=gram(v[history],v[ev])
    return (fit(a*c,b*d,r),fit((a+c)/2,(b+d)/2,r),fit(a,b,r))
def check():
    x=np.arange(20,dtype=float).reshape(-1,1);a,b=gram(x[:8],x[8:])
    p,q=center(a,b);np.testing.assert_allclose(p.mean(0),0.,atol=1e-14)
    np.testing.assert_allclose(np.diag(p).mean(),1.,atol=1e-14)
    np.testing.assert_allclose(q[0],center(a,b[:1])[1][0],atol=1e-14)
    assert np.linalg.eigvalsh(p*p).min()>-1e-12
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(100,1))
    o=t[[60]]-2*tr.H1;f,g=source(t,x,o);p,h=source(t,x,o-tr.DAY)
    x[59:,:4]*=10;ff,gg=source(t,x,o);pp,hh=source(t,x,o-tr.DAY)
    assert g.all() and h.all() and gg.all() and hh.all()
    np.testing.assert_equal(feature(f),feature(ff));np.testing.assert_equal(feature(p),feature(pp))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    x,ok=source(ht,hx,end);z,k=source(ht,hx,end-tr.DAY);ok&=k;u,v=feature(x),feature(z)
    keys=("cross","additive","recent","linear","cross96","additive96")
    pred={k:q.copy() for k in ("base",*keys)}
    adj=np.zeros(len(t),bool);mo=tr.month(t);marg=np.c_[u,v]
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        prev=np.flatnonzero(ok&(t<start-20*tr.DAY));ev=ok&(mo==m)
        if len(prev)<90 or not ev.any():continue
        adj|=ev
        for n,k in [(256,keys[:3]),(96,keys[-2:])]:
            hist=prev[-n:]
            for name,r in zip(k,arms(u,v,hist,ev,y[hist]-q[hist])):
                pred[name][ev]=np.clip(q[ev]+.5*r,0,1)
        trn=np.zeros(len(t),bool);trn[prev[-256:]]=True
        pred["linear"][ev]=tr.fit(marg,q,y,trn,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                  repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

