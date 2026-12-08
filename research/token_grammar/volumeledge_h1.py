"""H1-714: shares of minute volume tagged by location of minute close."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="37264b2d3351df510c905ec6a75a9accf39e41f2"
def tags(h,l,c):
    low=l.min(2,keepdims=True);high=h.max(2,keepdims=True)
    span=np.log(high/low);a=np.log(c/low)
    x=np.divide(a,span,out=np.full_like(a,.5),where=span>0)
    x=np.round(x,12)
    return (x>=.75).astype(int)-(x<=.25)
def ledge(z,v):
    n=v.sum(2);a=(z*v).sum(2);b=(abs(z)*v).sum(2)
    return np.c_[np.divide(a,n,out=z.mean(2),where=n>0),np.divide(b,n,out=abs(z).mean(2),where=n>0)]
def window(t,x,end):
    want=end[:,None]-60*np.arange(59,-1,-1)
    i=np.minimum(np.searchsorted(t,want),len(t)-1)
    return x[i].reshape(-1,6,10,5),(t[i]==want).all(1)
def view(a):
    op,hi,lo,cl,v=a.transpose(3,0,1,2)
    d=np.log(hi.max(2)/lo.min(2));wh=np.log(hi.max((1,2))/lo.min((1,2)))
    b=np.log(cl[:,:,-1]/op[:,:,0]);rv=np.roll(v,3,axis=-1)
    np.testing.assert_allclose(v.sum(2),rv.sum(2),rtol=1e-14)
    f=np.c_[np.divide(b,d,out=np.zeros_like(b),where=d>0),
            np.divide(d,wh[:,None],out=np.zeros_like(d),where=wh[:,None]>0)]
    z=tags(hi,lo,cl)
    return f,ledge(z,v),ledge(z,np.ones_like(v)),ledge(z,rv)
def check():
    h=np.array([[[8.,8.,8.]]]);l=np.ones_like(h)
    c=np.array([[[1.,2.,8.]]]);v=np.array([[[1.,2.,3.]]])
    z=tags(h,l,c);np.testing.assert_equal(z,[[[-1,0,1]]])
    np.testing.assert_equal(tags(h*10,l*10,c*10),z)
    np.testing.assert_equal(tags(h,h,h),np.zeros_like(z))
    np.testing.assert_equal(ledge(z,v),ledge(z,v*5))
    np.testing.assert_equal(ledge(z,v*0),ledge(z,np.ones_like(v)))
    t=np.arange(100)*60;x=np.tile([10.,14.,8.,12.,1.],(100,1));end=t[[80]]
    f,a=window(t,x,end);w=x.copy();w[81:]*=10;g,b=window(t,w,end)
    assert a.all() and b.all();np.testing.assert_equal(f,g)
def run(out):
    check();folder=Path("input");pins=tr.validate_minute_sources(folder,Path("input-manifest.json"))
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("M1",folder,60);z,ok=window(ht,hx,t-tr.H1-120);f,gg,uu,neg=view(z);del z,hx
    fs=dict(cross=np.c_[f,gg],uniform=np.c_[f,uu],rotated=np.c_[f,neg],margins=f)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==month)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_manifest_sha256=sha256(Path("input-manifest.json").read_bytes()).hexdigest(),reference_sha256=ref,
      h1_sha256=tr.SOURCE,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      rows_changed_vs_uniform=int(np.any(gg[adj]!=uu[adj],axis=1).sum()),
      decisions_vs_uniform=int(((pred["cross"]>p)!=(pred["uniform"]>p)).sum()),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
