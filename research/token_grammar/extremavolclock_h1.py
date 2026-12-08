"""H1-700: extrema brackets on within-fragment volume clock."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="1363da5a4bc3729ba69994625876a50d08eeea04"
def clock(v):
    den=v.sum(-1,keepdims=True)
    uniform=(np.arange(v.shape[-1])+.5)/v.shape[-1]
    return np.divide(v.cumsum(-1)-v/2,den,out=np.broadcast_to(uniform,v.shape).copy(),where=den>0)
def geom(h,l,m):
    up=(h==h.max(-1,keepdims=True));dn=(l==l.min(-1,keepdims=True))
    ah=up.argmax(-1);al=dn.argmax(-1);n=h.shape[-1]
    bh=n-1-up[...,::-1].argmax(-1);bl=n-1-dn[...,::-1].argmax(-1)
    ah,al,bh,bl=(np.take_along_axis(m,k[...,None],axis=-1)[...,0] for k in (ah,al,bh,bl))
    return np.stack((np.maximum(ah-bl,0)-np.maximum(al-bh,0),
         np.maximum(0,np.minimum(bh,bl)-np.maximum(ah,al)),(ah+bh-al-bl)/2),axis=0)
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
    return f,geom(hi,lo,clock(v)),geom(hi,lo,clock(np.ones_like(v))),geom(hi,lo,clock(rv))
def check():
    h=np.array([[5,4,3]]);l=np.array([[3,2,1]])
    v=np.ones_like(h,dtype=float)
    a=geom(h,l,clock(v));np.testing.assert_equal(a,geom(h,l,clock(v*0)))
    z=geom(h,l,clock(np.array([[1.,8.,1.]])))
    assert z[2,0]<a[2,0]<0
    t=np.arange(100)*60;x=np.tile([10.,14.,8.,12.,1.],(100,1));end=t[[80]]
    f,a=window(t,x,end);w=x.copy();w[81:]*=10;g,b=window(t,w,end)
    assert a.all() and b.all();np.testing.assert_equal(f,g)
def run(out):
    check();folder=Path("input");pins=tr.validate_minute_sources(folder,Path("input-manifest.json"))
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("M1",folder,60);z,ok=window(ht,hx,t-tr.H1-120);f,gg,uu,neg=view(z);del z,hx
    fs=dict(cross=np.c_[f,*gg],uniform=np.c_[f,*uu],rotated=np.c_[f,*neg],margins=f)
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
      rows_changed_vs_uniform=int(np.any(gg[:,adj]!=uu[:,adj],axis=(0,2)).sum()),
      decisions_vs_uniform=int(((pred["cross"]>p)!=(pred["uniform"]>p)).sum()),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
