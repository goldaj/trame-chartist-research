"""H1-749: directed coupling of price bodies and volume accents."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="71436bd3d7f41906e20de38d3c746c443330501e"
def accent(x):
    return (x[:,:,4:]>np.median(x[:,:,:4],axis=2,keepdims=True)).astype(float)
def lag(a,b):
    return (a[:,:,:-1]*b[:,:,1:]-b[:,:,:-1]*a[:,:,1:]).mean(2)
def window(t,x,end):
    want=end[:,None]-60*np.arange(59,-1,-1)
    i=np.minimum(np.searchsorted(t,want),len(t)-1)
    return x[i].reshape(-1,6,10,5),(t[i]==want).all(1)
def view(a):
    op,hi,lo,cl,v=a.transpose(3,0,1,2)
    amp=np.round(np.log(hi/lo),12);body=np.round(np.log(cl/op),12)
    z=(np.sign(body)*(abs(body)>.10*amp))[:,:,4:]
    u=accent(v);w=accent(amp)
    f=np.c_[z.mean(2),abs(z).mean(2),u.mean(2),w.mean(2)]
    return f,lag(u,z),lag(w,z),lag(np.roll(u,2,axis=2),z),(u*z).mean(2)
def check():
    a=np.array([[[1.,0.,0.,0.,0.,0.]]]);b=np.array([[[0.,1.,0.,0.,0.,0.]]])
    assert lag(a,b)[0,0]==.2 and lag(a[:,:,::-1],b[:,:,::-1])[0,0]==-.2
    x=np.arange(10,dtype=float)[None,None,:]
    np.testing.assert_equal(accent(x),np.ones((1,1,6)))
    x[:,:,:4]=100;np.testing.assert_equal(accent(x),np.zeros((1,1,6)))
    t=np.arange(100)*60;x=np.tile([10.,14.,8.,12.,1.],(100,1));x[:,4]=1+np.arange(100)%7;end=t[[80]]
    f,a=window(t,x,end);w=x.copy();w[81:]*=10;g,b=window(t,w,end)
    assert a.all() and b.all();np.testing.assert_equal(view(f),view(g))
    f=f.copy();f[:,:,:,4]*=5;np.testing.assert_equal(view(f),view(g))
def run(out):
    check();folder=Path("input");pins=tr.validate_minute_sources(folder,Path("input-manifest.json"))
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("M1",folder,60);z,ok=window(ht,hx,t-tr.H1-120);f,gg,uu,neg,sync=view(z);del z,hx
    fs=dict(cross=np.c_[f,gg],range_sign=np.c_[f,uu],rotated=np.c_[f,neg],synchronous=np.c_[f,sync],margins=f)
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
      decisions_vs_range=int(((pred["cross"]>p)!=(pred["range_sign"]>p)).sum()),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
