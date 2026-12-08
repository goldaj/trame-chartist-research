"""Tokenize exact, nonoverlapping local transpositions of candle text."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="b2fb356efbd2d25161335c02d3dd6c34e4c128ec"
def parse(b,w,fixed=False):
    n=b.shape[1];m=(b!=w).sum(1)
    count=np.zeros(len(b));net=count.copy()
    age=np.full(len(b),n);last=np.full(len(b),-2)
    for j in range(0,n-1,2 if fixed else 1):
        go=(b[:,j]!=b[:,j+1])&(b[:,j]==w[:,j+1])&(b[:,j+1]==w[:,j])&(last<j-1)
        count+=go;net+=go*b[:,j]
        last[go]=j;age[go]=n-2-j
    return np.c_[count/(n//2),net/(n//2),2*count/np.maximum(m,1),age/n]
def margins(b,w):
    return np.c_[(b==w).mean(1),b.mean(1),w.mean(1),b[:,-1]*w[:,-1]]
def check():
    from itertools import product,combinations
    b=np.array([[1,-1,1,-1]]);w=np.array([[1,1,-1,-1]]);z=np.array([[-1,1,1,-1]])
    np.testing.assert_equal(margins(b,w),margins(b,z))
    assert parse(b,w)[0,0]==.5 and parse(b,w,True)[0,0]==0 and parse(b,z,True)[0,0]==.5
    b=np.array(list(product((-1,1),repeat=4)));b=np.repeat(b,16,axis=0)
    w=np.tile(np.array(list(product((-1,1),repeat=4))),(16,1))
    out=parse(b,w)
    for a,c,row in zip(b,w,out):
        e=[i for i in range(3) if a[i]!=a[i+1] and a[i]==c[i+1] and a[i+1]==c[i]]
        opt=max(len(ix) for k in range(len(e)+1) for ix in combinations(e,k)
                if all(j-i>=2 for i,j in zip(ix,ix[1:])))
        assert opt/2==row[0]
    t=np.arange(75)*tr.H1;x=np.tile([10.,14.,9.,11.,1.],(75,1));o=t[[55]]
    f,a=source(t,x,o);x[56:,:4]*=10
    g,c=source(t,x,o);assert a.all() and c.all();np.testing.assert_equal(f,g)
def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.H1)
    op,hi,lo,cl=np.moveaxis(a,-1,0)
    b=np.sign(np.round(cl-op,12));w=np.sign(np.round(np.minimum(op,cl)-lo-(hi-np.maximum(op,cl)),12))
    m=margins(b,w);x=parse(b,w);f=parse(b,w,True);s=parse(b,np.c_[np.roll(w[:,:15],1,axis=1),w[:,15]])
    obs=dict(cross=np.c_[m,x],fixed=np.c_[m,f],rotated=np.c_[m,s],margins=m)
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
      windows_any_pct={k:float(100*(v[adj,0]>0).mean()) for k,v in (("current",x),("fixed",f),("rotated",s))},
      hamming_resolved_mean_pct={k:float(100*v[adj,2].mean()) for k,v in (("current",x),("fixed",f),("rotated",s))},
      window_diff_vs_fixed_pct=float(100*np.any(x[adj]!=f[adj],axis=1).mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
