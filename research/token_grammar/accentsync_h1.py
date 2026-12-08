"""H1-657: causal event pairing by two priority rules."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="531bf3b5805f3e4b50785a0f9778d40040b6065d"
def pair(a,b,recent):
    n,k=a.shape; waiting=np.zeros((2,n,k),bool);trace=np.full((n,k,2,2),-1)
    ids=np.arange(k)
    for j in range(k):
        for kind,events in enumerate((a,b)):
            ready=waiting[1-kind]&(ids>=j-3)
            hit=events[:,j]&ready.any(1)
            rows=np.flatnonzero(hit)
            if recent:match=np.where(ready,ids,-1).max(1)[hit]
            else:match=np.where(ready,ids,k).min(1)[hit]
            trace[hit,j,kind,kind]=j
            trace[hit,j,kind,1-kind]=match
            waiting[1-kind,rows,match]=False
            waiting[kind,:,j]=events[:,j]&~hit
    return trace
def pack(p,s):
    t=p.reshape(len(s),-1,2);valid=t[:,:,0]>=0;n=valid.sum(1)
    lag=np.where(valid,t[:,:,1]-t[:,:,0],0);r=np.arange(len(s))[:,None]
    return np.c_[n/s.shape[1],lag.sum(1)/np.maximum(1,n)/3,
                 (s[r,np.maximum(t[:,:,0],0)]*valid).sum(1)/s.shape[1],abs(lag).sum(1)/np.maximum(1,n)/3]
def encode(x,v):
    op,hi,lo,cl=x[:,-12:,:].transpose(2,0,1)
    body=np.round(cl-op,12); span=np.round(hi-lo,12)
    a=(span>0)&(abs(body)>=.6*span)
    b=(v[:,-13:-1]>0)&(v[:,-12:]>=1.5*v[:,-13:-1])
    s=np.sign(body)
    p=pair(a,b,False);r=pair(a,b,True)
    simult=a&b
    u=np.c_[simult.mean(1),np.zeros(len(s)),(s*simult).mean(1),np.zeros(len(s))]
    m=np.c_[a.mean(1),b.mean(1),body.sum(1)/np.maximum(abs(body).sum(1),1e-14),s[:,-1]]
    return m,pack(p,s),pack(r,s),u
def check():
    a=np.array([[1,1,0,0,0,0]],bool);b=np.array([[0,0,0,1,1,1]],bool)
    p=pair(a,b,False);r=pair(a,b,True)
    assert p[0,3,1].tolist()==[0,3] and r[0,3,1].tolist()==[1,3]
    assert p[0,4,1].tolist()==[1,4] and r[0,4,1].tolist()==[-1,-1]
    for k,out in [(False,p),(True,r)]:
        np.testing.assert_equal(pair(a[:,:4],b[:,:4],k),out[:,:4])
        np.testing.assert_equal(pair(a,b,k)[:,:4],out[:,:4])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1
    f,v,ok=visible(t,x,o);g=x.copy();g[54:]*=10;hh,w,ok2=visible(t,g,o)
    assert ok.all() and ok2.all()
    for i,j in zip(encode(f,v),encode(hh,w)):np.testing.assert_equal(i,j)
def visible(t,x,o):
    h,ok=source(t,x,o)
    want=o[:,None]-np.arange(12,-1,-1)*tr.H1
    i=np.minimum(np.searchsorted(t,want),len(t)-1)
    return h,x[i,4],ok&(t[i]==want).all(1)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,v,ok=visible(ht,hx,t-2*tr.H1);m,f,r,u=encode(x,v)
    obs=dict(cross=np.c_[m,f],recent=np.c_[m,r],margins=m,simultaneous=np.c_[m,u])
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);te=ok&(mo==month)
        if train.sum()<720 or not te.any(): continue
        adj|=te
        for kn,v in obs.items():pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      paired_windows=int((f[adj,0]>0).sum()),count_differs=int((f[adj,0]!=r[adj,0]).sum()),
      different_words=int((f[adj]!=r[adj]).any(1).sum()),
      changed_vs_recent=int(((pred["cross"]>p)!=(pred["recent"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
