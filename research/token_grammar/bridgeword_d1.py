"""Emit a persistence bridge only when its third letter has closed."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
PROTOCOL="4323abedeede8f7ca3d75c2035ec9643f1d26c5a"
SEED=20261208

def bridges(r,v,gate):
    s=np.sign(r)
    present=(s[:,:-2]==s[:,2:])&(s[:,:-2]!=0)&(s[:,1:-1]!=s[:,2:])
    if gate:
        mid=v[:,1:-1]
        present&=(mid<=1)&(mid*mid<=v[:,:-2]*v[:,2:])
    return np.where(present,s[:,2:],0)

def pack(r,v,gate):
    z=bridges(r,v,gate)
    last=np.max(np.where(z!=0,np.arange(z.shape[1]),-1),axis=1)
    flag=last>=0
    age=np.where(flag,(z.shape[1]-1-last)/z.shape[1],0)
    return np.c_[(z>0).mean(1),(z<0).mean(1),z[np.arange(len(z)),np.maximum(last,0)],age],z

def check():
    check_source()
    a=np.array([[1.,-1.,1.]])
    b=np.array([[2.,.5,2.]])
    assert bridges(a[:,:2],b[:,:2],True).shape==(1,0)
    assert bridges(a,b,True)[0,0]==1
    assert bridges(a,b[:,[1,0,2]],True)[0,0]==0
    assert bridges(a,b[:,[1,0,2]],False)[0,0]==1

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    ii=np.r_[np.random.default_rng(SEED).permutation(15),15]
    c,zc=pack(r,v,True);f,zf=pack(r,v,False);w,zw=pack(r,v[:,ii],True)
    m=np.c_[np.sign(r).mean(1),np.sign(r[:,-1]),np.clip(abs(r).mean(1),0,4)/4,
               np.clip(v.mean(1),0,4)/4,np.sign(r[:,-1])!=np.sign(r[:,-2])]
    obs=dict(cross=np.c_[m,c],open_gate=np.c_[m,f],shuffled=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,v_ in obs.items(): pred[kn][ev]=tr.fit(v_,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v_[~adj],q[~adj]) for v_ in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      ambiguous_suffix=int((adj&m[:,-1].astype(bool)).sum()),
      bridges={k:dict(n=int((v_[adj]!=0).sum()),windows=int((adj&(v_!=0).any(1)).sum()))
         for k,v_ in (("current",zc),("open_gate",zf),("shuffled",zw))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
