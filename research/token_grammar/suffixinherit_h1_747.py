"""H1-747: chronological hierarchical suffix residual forecasts."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="98251cbc6ee41a6b30a390ee584c2784d539a61c"
def features(w):
    a=word(w)[:,:,-4:]
    z=((a[:,0]+1)*3+a[:,1]+1).astype(int)
    powers=np.array([729,81,9,1]);return z@powers,z[:,::-1]@powers
def tables(x,r):
    heir=np.zeros(1);margins=[]
    for k in range(1,5):
        d=9**k;i=x%d
        n=np.bincount(i,minlength=d);v=np.bincount(i,weights=r,minlength=d)
        parent=heir[np.arange(d)%(d//9)]
        heir=(v+24*parent)/(n+24);margins.append(v/(n+24))
    return heir,margins,n
def check():
    x=np.array([0,729]); r=np.array([.3,.1])
    h,m,n=tables(x,r)
    assert h[1458]==h[2187] and 0<h[1458]<.3 and n[1458]==0 and m[-1][1458]==0
    assert h[1]==0
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(features(f),features(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);w,b=features(x)
    keys=("cross","flat","parallel","prefix")
    pred={k:q.copy() for k in ("base",*keys)}
    adj=np.zeros(len(t),bool);mo=tr.month(t);empty=0;counts=[]
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        use=np.flatnonzero(ok&(t<start-20*tr.H1))[-1440:];ev=ok&(mo==m)
        if len(use)<720 or not ev.any():continue
        r=y[use]-q[use];a,f,c=tables(w[use],r);z,_,_=tables(b[use],r)
        u=w[ev];v=b[ev];adj|=ev;counts.extend(c[u].tolist());empty+=int((c[u]==0).sum())
        fs=dict(cross=a[u],flat=f[-1][u],parallel=np.mean([p[u%(9**k)] for k,p in enumerate(f,1)],axis=0),prefix=z[v])
        for k,r in fs.items():pred[k][ev]=np.clip(q[ev]+.5*r,0,1)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      unseen_leaves=empty,median_leaf_train_count=float(np.median(counts)),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
