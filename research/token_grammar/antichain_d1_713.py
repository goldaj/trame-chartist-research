"""D1-713: retain undominated candles in candle strength space."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.rotationshelter_d1 import gather
PROTOCOL="ed5e11a6c59ec83cca77a29999367fc301c83a0a"
def fields(x,v):
    a=abs(x);b=abs(v); c=a[:,:,None]-a[:,None,:];d=b[:,:,None]-b[:,None,:]
    front=~(((c>=0)&(d>=0)&((c>0)|(d>0))).any(axis=1))
    union=(a==a.max(1,keepdims=True))|(b==b.max(1,keepdims=True))
    assert np.all(front.any(1)) and np.all(union.any(1))
    return front,union
def channel(a):
    op,hi,lo,cl=np.log(a[:,:,:4]).transpose(2,0,1)
    r=np.round(hi-lo,12)
    div=lambda x:np.divide(np.round(x,12),r,out=np.zeros_like(r),where=r>1e-14)
    return div(cl-op),div(hi-np.maximum(op,cl)-np.minimum(op,cl)+lo)
def desc(x,v,f):
    n=f.sum(1);j=np.arange(f.shape[1])
    return np.c_[n/f.shape[1],(f*j).sum(1)/n/(len(j)-1),(f*x).sum(1)/n,
                 (f*v).sum(1)/n,f[:,len(j)//2:].sum(1)/n]
def check():
    a=np.array([[.9,.4,.6,.1]]);b=np.array([[.4,.9,.6,.1]])
    x,u=fields(a,b)
    np.testing.assert_equal(x,[[True,True,True,False]])
    np.testing.assert_equal(u,[[True,True,False,False]])
    c,_=fields(a,b[:,[1,0,2,3]])
    np.testing.assert_equal(c,[[True,False,False,False]])
    d,_=fields(a*0,b*0);assert d.all()
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(len(t),1));o=t[[80]]
    a,ok=gather(t,x,o,24);x[81:,:4]*=10
    b,g=gather(t,x*9,o,24)
    assert ok.all() and g.all()
    np.testing.assert_allclose(channel(a),channel(b),atol=1e-12)
def run(out):
    check();root=Path(".");folder=root/"input"
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(root,38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=gather(ht,hx,t-tr.DAY,24)
    b,w=channel(a);f,u=fields(b,w);v=np.roll(w,5,axis=1);g,_=fields(b,v)
    m=np.c_[b.mean(1),w.mean(1),abs(b).mean(1),abs(w).mean(1),b[:,-1],w[:,-1]]
    mats=dict(cross=np.c_[m,desc(b,w,f)],union=np.c_[m,desc(b,w,u)],
         rotated=np.c_[m,desc(b,v,g)],margins=m)
    pred={k:q.copy() for k in ("base",*mats)};mo=tr.month(t);adj=np.zeros(len(t),bool)
    for h in np.unique(mo):
        start=int(h.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==h)
        if train.sum()<90 or not ev.any():continue
        assert t[train].max()<t[ev].min()
        adj|=ev
        for k,r in mats.items():pred[k][ev]=tr.fit(r,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      different_fronts_vs_union=int(np.sum(ok&(f!=u).any(1))),different_fronts_vs_rotated=int(np.sum(ok&(f!=g).any(1))),
      median_selected={k:float(np.median(v[ok].sum(1))) for k,v in (("joint",f),("union",u),("rotated",g))},
      repairs_harms={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()},
      changed_vs_cross={k:int(np.sum((v>p)!=(pred["cross"]>p))) for k,v in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
