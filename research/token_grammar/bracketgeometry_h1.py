"""H1-691: typed distances of minute extrema brackets."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="8cbef4dd49a691a5b900cee2aa1150a94ead1a68"
def geom(h,l):
    up=(h==h.max(-1,keepdims=True));dn=(l==l.min(-1,keepdims=True))
    ah=up.argmax(-1);al=dn.argmax(-1);n=h.shape[-1]
    bh=n-1-up[...,::-1].argmax(-1);bl=n-1-dn[...,::-1].argmax(-1)
    gap=np.maximum(ah-bl,0)-np.maximum(al-bh,0)
    overlap=np.maximum(0,np.minimum(bh,bl)-np.maximum(ah,al)+1)
    center=(ah+bh-al-bl)/2
    return np.stack((gap,overlap,center),axis=0)/10
def orders(h,l):
    up=(h==h.max(-1,keepdims=True));dn=(l==l.min(-1,keepdims=True))
    ah=up.argmax(-1);al=dn.argmax(-1);n=h.shape[-1]
    bh=n-1-up[...,::-1].argmax(-1);bl=n-1-dn[...,::-1].argmax(-1)
    return (bl<ah).astype(int)-(bh<al),np.sign(ah-al)
def window(t,x,end):
    want=end[:,None]-60*np.arange(59,-1,-1)
    i=np.minimum(np.searchsorted(t,want),len(t)-1)
    return x[i].reshape(-1,6,10,5),(t[i]==want).all(1)
def view(a):
    op,hi,lo,cl=a[...,:4].transpose(3,0,1,2)
    d=np.log(hi.max(2)/lo.min(2));wh=np.log(hi.max((1,2))/lo.min((1,2)))
    b=np.log(cl[:,:,-1]/op[:,:,0]);cross,first=orders(hi,lo)
    gg=geom(hi,lo)
    lh=np.roll(hi,3,axis=2);ll=np.roll(lo,3,axis=2)
    np.testing.assert_equal(hi.max(2),lh.max(2));np.testing.assert_equal(lo.min(2),ll.min(2))
    shifted,_=orders(lh,ll)
    f=np.c_[np.divide(b,d,out=np.zeros_like(b),where=d>0),
            np.divide(d,wh[:,None],out=np.zeros_like(d),where=wh[:,None]>0)]
    return f,cross,gg,geom(lh,ll)
def check():
    a,b=orders(np.array([[5,4,5],[5,4,3],[3,4,5]]),np.array([[3,2,3],[3,2,1],[1,2,3]]))
    np.testing.assert_equal(a,[0,-1,1]);np.testing.assert_equal(b,[-1,-1,1])
    gh=np.array([[5,4,3],[5,4,3],[5,4,5]])
    gl=np.array([[3,2,1],[3,1,2],[3,2,3]])
    g=geom(gh,gl)
    np.testing.assert_equal(g[0],[-.2,-.1,0.])
    np.testing.assert_equal(g[1],[0.,0.,.1])
    t=np.arange(100)*60;x=np.tile([10.,14.,8.,12.,1.],(100,1));end=t[[80]]
    f,a=window(t,x,end);w=x.copy();w[81:,:4]*=10;g,b=window(t,w,end)
    assert a.all() and b.all();np.testing.assert_equal(f,g)
    d,_=orders(np.array([[5,4,3]]),np.array([[1,2,3]]));assert d[0]==0
def run(out):
    check();folder=Path("input");pins=tr.validate_minute_sources(folder,Path("input-manifest.json"))
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("M1",folder,60);z,ok=window(ht,hx,t-tr.H1-120);f,ords,gg,neg=view(z);del z,hx
    fs=dict(cross=np.c_[f,*gg],center=np.c_[f,gg[2]],edge=np.c_[f,*gg[:2]],
            rotated=np.c_[f,*neg],strict=np.c_[f,ords,(ords==0).mean(1)],margins=f)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==month)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    with np.load(Path("exotic682/a/private_predictions.npz"),allow_pickle=False) as old:
        np.testing.assert_array_equal(pred["strict"],old["cross"])
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_manifest_sha256=sha256(Path("input-manifest.json").read_bytes()).hexdigest(),reference_sha256=ref,
      h1_sha256=tr.SOURCE,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      strict_uncertain=int((ords[adj]==0).sum()),geometry_diff_after_rotation=int(np.any(gg[:,adj]!=neg[:,adj],axis=0).sum()),
      decisions_vs_strict=int(((pred["cross"]>p)!=(pred["strict"]>p)).sum()),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
