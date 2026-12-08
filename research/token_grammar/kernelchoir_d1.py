"""D1-612: nested frozen local pattern bank."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="2d491dc87e20822777ba949e2230269d9b2bc7d8"
def bank():
    rng=np.random.default_rng(20261208)
    w=rng.normal(size=(128,6));w-=w.mean(1,keepdims=True)
    w/=np.linalg.norm(w,axis=1,keepdims=True)
    return w,rng.uniform(-.5,.5,128),2**(np.arange(128)%3)
def patches(x,g):
    j=np.arange(x.shape[1]-2*g)[:,None]+g*np.arange(3)[None,:]
    return x[:,j,:].reshape(len(x),len(j),6)
def fields(x,fs,n):
    w,bias,d=fs;f=np.empty((len(x),n,2))
    for g in (1,2,4):
        k=np.flatnonzero(d[:n]==g)
        r=patches(x,g)@w[k].T+bias[k]
        f[:,k,0]=(r>0).mean(1);f[:,k,1]=r.max(1)
    return f.reshape(len(x),2*n)
def check():
    a=np.array([[[1,0],[1,0],[-1,0],[-1,0]]*4]);b=a[:,[0,2,1,3]+list(range(4,16)),:]
    assert sorted(map(tuple,a[0]))==sorted(map(tuple,b[0])) and not np.array_equal(fields(a,bank(),32),fields(b,bank(),32))
    y=np.stack([np.arange(16),np.arange(16)],axis=1)[None,:,:]
    assert patches(y,4).shape==(1,8,6)
    np.testing.assert_equal(patches(y,4)[0,0],[0,0,4,4,8,8])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(word(f),word(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);i,ok=source(ht,hx,t-tr.DAY-2*tr.H1);b,z=word(i).transpose(1,0,2)
    m=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            z.mean(1),abs(z).mean(1),z[:,-4:].mean(1),abs(z[:,-4:]).mean(1)]
    x=np.stack((b,z),2);f=bank();perm=np.random.default_rng(20261209).permutation(16)
    a=fields(x,f,128);r=fields(x[:,perm,:],f,32)
    fs=dict(cross=np.c_[m,a[:,:64]],frugal=np.c_[m,a[:,:16]],wide=np.c_[m,a],permute=np.c_[m,r],margins=m)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      width={k:v.shape[1] for k,v in fs.items()},
      changed_features_by_permutation=int(np.any(a[:,:64]!=r,axis=1).sum()),
      seeds=[20261208,20261209],
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},
      changed_from_cross={k:int(((w>p)!=(pred["cross"]>p)).sum()) for k,w in pred.items() if k!="cross"},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
