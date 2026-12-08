"""D1-587: Lyndon factors on fully closed candle words."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="8ca32d5ead78836a893f3a1d681bff60f9722479"
from itertools import product
def word(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    b=np.round(cl-op,12); span=np.round(hi-lo,12)
    return np.where(abs(b)>.1*span,np.sign(b),0).astype(int)
def factors(a):
    i=0;n=len(a);l=[]
    while i<n:
        j=i+1;k=i
        while j<n and a[k]<=a[j]:
            k=i if a[k]<a[j] else k+1
            j+=1
        length=j-k
        while i<=k:
            l.append(length);i+=length
    return l
def rotate(l):return l[1:]+l[:1]
def fields(z,lengths):
    e=np.cumsum(lengths)
    s=np.diff(np.r_[0,np.cumsum(z)[e-1]])
    return [len(lengths)/16,max(lengths)/16,lengths[-1]/16,s[-1]/16,s@e/256,(s==0).mean()]
def check():
    for k in range(1,9):
        for a in product(range(2),repeat=k):
            lens=factors(a);assert sum(lens)==k and sorted(lens)==sorted(rotate(lens))
            t=0;ss=[]
            for n in lens:
                f=a[t:t+n];t+=n
                assert all(f<f[j:]+f[:j] for j in range(1,n))
                ss.append(f)
            assert all(v>=w for v,w in zip(ss,ss[1:]))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(word(f),word(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1);z=word(x)
    f=np.c_[z.mean(1),abs(z).mean(1),z[:,-4:].mean(1),abs(z[:,-4:]).mean(1)]
    main=[factors(w) for w in z.tolist()]
    other=[factors(w) for w in np.array([1,0,2])[z+1].tolist()]
    rotated=[rotate(l) for l in main]
    labs=dict(cross=main,alphabet=other,rotate=rotated)
    fs={k:np.c_[f,np.array([fields(w,ll) for w,ll in zip(z,l)])] for k,l in labs.items()}
    fs["margins"]=f
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==month)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      different_cuts={k:int(sum(adj[i] and a!=b for i,(a,b) in enumerate(zip(main,l)))) for k,l in labs.items() if k!="cross"},
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      mean_factors=float(np.array([len(l) for l in main])[adj].mean()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
