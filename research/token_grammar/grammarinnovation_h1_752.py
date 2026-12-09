"""H1-752: grammar innovations with disjoint reconstruction and decoder origins."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="916bdc06eeff3f85fb953dde80539d49e80d4419"
def feature(x,old):
    w=word(x).reshape(-1,2,4,4);v=word(old).reshape(-1,2,4,4)
    a=np.c_[v.mean(3).reshape(-1,8),abs(v).mean(3).reshape(-1,8),w[:,1].mean(2),abs(w[:,1]).mean(2)]
    return a,w[:,0].mean(2)
def recover(x,y,lex):
    a=x[lex];m=a.mean(0);s=np.maximum(1.,a.std(0));u=(a-m)/s
    b=y[lex];v=b.mean(0);n=len(u)
    w=np.linalg.solve(u.T@u/n+.1*np.eye(u.shape[1]),u.T@(b-v)/n)
    return (x-m)/s@w+v,v
def contrasts(x,y,u):
    v=y-u
    return dict(cross=np.c_[x,np.clip(v,-.5,.5)],raw=np.c_[x,y],raw_clipped=np.c_[x,np.clip(y,-.5,.5)],innovation=np.c_[x,v],margins=x)
def check():
    x=np.arange(100,dtype=float)[:,None]/20;z=.2*x;lex=np.arange(40)
    a,b=recover(x,z,lex);w=z.copy();w[40:]=77
    c,d=recover(x,w,lex)
    np.testing.assert_equal(a,c);np.testing.assert_equal(b,d)
    assert np.mean((a[:40]-z[:40])**2)<np.mean((b-z[:40])**2)
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(100,1))
    o=t[[60]]-2*tr.H1;f,g=source(t,x,o);p,h=source(t,x,o-24*tr.H1)
    x[59:,:4]*=10;ff,gg=source(t,x,o);pp,hh=source(t,x,o-24*tr.H1)
    assert g.all() and h.all() and gg.all() and hh.all()
    np.testing.assert_equal(feature(f,p),feature(ff,pp))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,ok=source(ht,hx,end);old,v=source(ht,hx,end-24*tr.H1);ok&=v;f,g=feature(x,old)
    keys=("cross","raw","raw_clipped","innovation","margins")
    pred={k:q.copy() for k in ("base",*keys)}
    adj=np.zeros(len(t),bool);mo=tr.month(t);errors=np.zeros(2);clipped=0
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        hist=np.flatnonzero(ok&(t<start-20*tr.H1))[-1440:];ev=ok&(mo==m)
        if len(hist)<720 or not ev.any():continue
        cut=len(hist)//2;lex=hist[:cut];train=np.zeros(len(t),bool);train[hist[cut:]]=True
        assert t[lex[-1]]<t[train].min()<t[ev].min()
        u,b=recover(f,g,lex);adj|=ev
        errors+=[np.square(u[ev]-g[ev]).sum(),np.square(b-g[ev]).sum()]
        clipped+=int((abs(u[ev]-g[ev])>.5).sum())
        for kn,v in contrasts(f,g,u).items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
            reconstruction_mse=(errors/(4*adj.sum())).tolist(),fraction_clipped=clipped/(4*adj.sum()),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

