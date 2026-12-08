"""D1-605: typed gapped quotations and fixed randomized Fourier decoder."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="b5feeed3128e0d4eba6ab9f8b110a0c154448bb0"
def terms(b,w,g):
    a=b[:,:-2*g];m=b[:,g:-g];z=b[:,2*g:]
    match=(a!=0)&(m==-a)&(z==a)
    return match,match*a*w[:,g:-g]
def pack(b,w,gs):
    cols=[]
    for g in gs:cols.extend(v.mean(1) for v in terms(b,w,g))
    return np.column_stack(cols)
def rff(f,train,omega,phase):
    tmp=(f-f[train].mean(0))/np.maximum(.1,f[train].std(0))
    return np.c_[f,np.sqrt(2/len(phase))*np.cos(tmp@omega+phase)]
def check():
    a=np.array([[1,-1,1,-1]]);b=np.array([[1,1,-1,-1]]);w=np.ones_like(a)
    assert sorted(a[0])==sorted(b[0]) and pack(a,w,[1])[0,0]==1 and pack(b,w,[1])[0,0]==0
    v=np.c_[a,b];ww=np.ones_like(v)
    for k in range(3,v.shape[1]+1):
        for short,full in zip(terms(v[:,:k],ww[:,:k],1),terms(v,ww,1)):
            np.testing.assert_equal(short,full[:,:k-2])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(word(f),word(g))
    u=np.array([[1.,2.],[2.,4.],[3.,5.]])
    z=u.copy();z[2]=[100,200];trn=np.array([True,True,False])
    p=(np.ones((2,2)),np.zeros(2))
    np.testing.assert_equal(rff(u,trn,*p)[:2],rff(z,trn,*p)[:2])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1);b,z=word(x).transpose(1,0,2)
    f=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            z.mean(1),abs(z).mean(1),z[:,-4:].mean(1),abs(z[:,-4:]).mean(1)]
    d=pack(b,z,[1,2,4]);lag=pack(b,np.c_[np.zeros(len(z),dtype=z.dtype),z[:,:-1]],[1,2,4])
    fs=dict(cross=np.c_[f,d],adjacent=np.c_[f,d[:,:2]],lag=np.c_[f,lag],margins=f)
    u=fs["cross"];rng=np.random.default_rng(20261208)
    omega=rng.normal(size=(u.shape[1],64))/np.sqrt(u.shape[1])
    phase=rng.uniform(0,2*np.pi,size=64)
    pred={k:q.copy() for k in ("base",*fs,"nonlinear")};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
        pred["nonlinear"][ev]=tr.fit(rff(u,train,omega,phase),q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      gapped_occurs={k:int((d[:,i]>0).sum()) for k,i in [(1,0),(2,2),(4,4)]},
      lag_differences=int(np.any(lag!=d,axis=1).sum()),seed=20261208,
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},
      changed_from_cross={k:int(((w>p)!=(pred["cross"]>p)).sum()) for k,w in pred.items() if k!="cross"},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
