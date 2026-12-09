"""H1-744: intrasegment placement of minute volume among closing ranks."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="1c50e407123808ed55b4c94b1f68922ecb6e7fde"
def weights(v):
    z=v.sum(2,keepdims=True)
    return np.divide(v,z,out=np.full_like(v,.1),where=z>0)
def rank(cl):
    a=np.zeros_like(cl)
    for i in range(10):
        a+=np.sign(cl-cl[:,:,i:i+1])
    return a/9
def pack(w,z):
    return np.c_[(w*z).sum(2)-z.mean(2),(w*z*z).sum(2)-(z*z).mean(2)]
def window(t,x,end):
    want=end[:,None]-60*np.arange(59,-1,-1)
    i=np.minimum(np.searchsorted(t,want),len(t)-1)
    return x[i].reshape(-1,6,10,5),(t[i]==want).all(1)
def view(a):
    op,hi,lo,cl,v=a.transpose(3,0,1,2)
    d=np.log(hi.max(2)/lo.min(2));wh=np.log(hi.max((1,2))/lo.min((1,2)))
    b=np.log(cl[:,:,-1]/op[:,:,0]);amp=np.round(np.log(hi/lo),12)
    z=rank(cl);w=weights(v)
    f=np.c_[np.divide(b,d,out=np.zeros_like(b),where=d>0),
            np.divide(d,wh[:,None],out=np.zeros_like(d),where=wh[:,None]>0),(w*w).sum(2)]
    return f,pack(w,z),pack(weights(amp),z),pack(np.roll(w,3,axis=2),z)
def check():
    a=np.arange(10,dtype=float)[None,None,:];z=rank(a)
    np.testing.assert_equal(z[0,0,[0,9]],[-1,1])
    w=np.zeros_like(z);w[:,:,9]=1
    assert pack(w,z)[0,0]>.99 and pack(np.roll(w,3,axis=2),z)[0,0]<0
    np.testing.assert_allclose(pack(weights(w*0),z),0,atol=1e-14)
    t=np.arange(100)*60;x=np.tile([10.,14.,8.,12.,1.],(100,1));x[:,4]=1+np.arange(100)%7;end=t[[80]]
    f,a=window(t,x,end);w=x.copy();w[81:]*=10;g,b=window(t,w,end)
    assert a.all() and b.all();np.testing.assert_equal(view(f),view(g))
    f=f.copy();f[:,:,:,4]*=5;np.testing.assert_equal(view(f),view(g))
def run(out):
    check();folder=Path("input");pins=tr.validate_minute_sources(folder,Path("input-manifest.json"))
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("M1",folder,60);z,ok=window(ht,hx,t-tr.H1-120);f,gg,uu,neg=view(z);del z,hx
    fs=dict(cross=np.c_[f,gg],range_weight=np.c_[f,uu],rotated=np.c_[f,neg],margins=f)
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
      rows_changed_vs_range=int(np.any(gg[adj]!=uu[adj],axis=1).sum()),
      decisions_vs_range=int(((pred["cross"]>p)!=(pred["range_weight"]>p)).sum()),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
