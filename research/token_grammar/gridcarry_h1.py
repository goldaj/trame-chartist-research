"""H1-715: signed grid carries with locally frozen scale."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="7ea27f024611feb1db2873aeeeb7fd881e95d5cf"
def cells(x,phase):
    _,h,l,c=x.transpose(2,0,1)
    scale=np.median(h[:,:4]-l[:,:4],axis=1)[:,None]
    d=np.divide(c[:,3:]-c[:,3:4],scale,out=np.zeros_like(c[:,3:]),where=scale>0)
    return np.floor(np.round(d+phase,11)).astype(int)
def pack(a):
    s=np.sign(a)
    last=np.zeros(a.shape[0]);active=last.copy();flips=last.copy();length=last.copy();longest=last.copy()
    for b in s.T:
        nz=b!=0
        flips+=nz&(last!=0)&(last!=b)
        active+=nz&(last!=0)
        length=np.where(nz,np.where(last==b,length+1,1),length)
        longest=np.maximum(longest,length)
        last=np.where(nz,b,last)
    return np.c_[(s!=0).mean(1),np.clip(a,-3,3).mean(1)/3,flips/np.maximum(active,1),longest/6]
def fields(x):
    b,k=word(x).transpose(1,0,2)
    m=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            k.mean(1),abs(k).mean(1),k[:,-4:].mean(1),abs(k[:,-4:]).mean(1)]
    a=np.diff(cells(x,0),axis=1).reshape(-1,2,6)
    d=np.diff(cells(x,.5),axis=1).reshape(-1,2,6)
    def collect(v):return np.c_[m,pack(v[:,0]),pack(v[:,1])]
    return dict(cross=collect(a),phase=collect(d),permuted=collect(a[:,:,[0,2,4,1,3,5]]),margins=m)
def check():
    a=np.array([[1,1,1,-1,-1,-1]])
    p=pack(a);q=pack(a[:,[0,3,1,4,2,5]])
    np.testing.assert_equal(p[:,:2],q[:,:2]);assert p[0,2]<q[0,2] and p[0,3]>q[0,3]
    x=np.arange(128,dtype=float).reshape(2,16,4)*.03;x[:,:,1]+=1;x[:,:,2]-=1
    np.testing.assert_equal(cells(x,0),cells(x+np.log(5),0))
    assert not np.diff(cells(np.ones_like(x),0)).any()
    y=x.copy();y[:,13:]*=2
    for p in (0,.5):np.testing.assert_equal(cells(x,p)[:,:10],cells(y,p)[:,:10])
    np.testing.assert_equal(fields(x),fields(x+np.log(5)))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,ok=source(ht,hx,end);fs=fields(x)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==m)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
            feature_rows_changed={k:int(np.any(v[adj,8:]!=fs["cross"][adj,8:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

