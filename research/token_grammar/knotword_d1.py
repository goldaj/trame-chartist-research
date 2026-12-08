"""Hierarchical daily phrase via two maximum deviations from endpoint chords."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
PROTOCOL="2cced8e317e6ece42fbc9625ff05bb251e64d3b9"

def deviation(x,a,b):
    if b-a<2:return None
    ids=np.arange(a+1,b)
    delta=x[ids]-x[a]-(x[b]-x[a])*(ids-a)/(b-a)
    i=int(np.argmax(np.round(abs(delta),12)))
    return int(ids[i]),float(delta[i])

def cut(r):
    x=np.r_[0,np.cumsum(r)];n=len(r)
    p,_=deviation(x,0,n)
    both=[d for d in (deviation(x,0,p),deviation(x,p,n)) if d is not None]
    j,_=max(both,key=lambda a:round(abs(a[1]),12))
    return p,j

def fields(r,p,j):
    x=np.r_[0,np.cumsum(r)];n=len(r);den=max(np.ptp(x),1e-14)
    d=x[p]-(x[n]*p/n)
    if j is None:
        return [p/n,0,x[p]/(p*den),(x[n]-x[p])/((n-p)*den),0,d/den,0,0]
    a,b=sorted([p,j])
    lo,hi=(0,p) if j<p else (p,n)
    e=x[j]-x[lo]-(x[hi]-x[lo])*(j-lo)/(hi-lo)
    return [p/n,j/n,x[a]/(a*den),(x[b]-x[a])/((b-a)*den),
            (x[n]-x[b])/((n-b)*den),d/den,e/den,np.sign(j-p)]

def check():
    check_source()
    a=np.r_[np.ones(8),-np.ones(8)]; b=np.resize([1.,-1.],16)
    assert sorted(a)==sorted(b) and cut(a)[0]==8 and cut(b)[0]!=8
    u,v=cut(a);assert u!=v
    np.testing.assert_allclose(fields(a,u,v),fields(a*9,u,v))
    assert cut(np.zeros(16))==(1,2)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    old,_,ok2=source(ht,hx,t-8*tr.DAY);ok&=ok2
    cc=list(map(cut,r));ss=list(map(cut,old))
    x=np.array([fields(a,*c) for a,c in zip(r,cc)])
    f=np.array([fields(a,5,11) for a in r]); w=np.array([fields(a,*c) for a,c in zip(r,ss)])
    z=np.array([fields(a,c[0],None) for a,c in zip(r,cc)])
    m=np.c_[np.clip(r.sum(1),-12,12)/12,np.clip(abs(r).mean(1),0,4)/4,
               np.clip(r[:,-1],-4,4)/4,np.clip(v.mean(1),0,4)/4]
    obs=dict(cross=np.c_[m,x],fixed=np.c_[m,f],stale=np.c_[m,w],root=np.c_[m,z],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,v_ in obs.items(): pred[kn][ev]=tr.fit(v_,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v_[~adj],q[~adj]) for v_ in pred.values())
    arr=np.array(cc)[adj]; st=np.array(ss)[adj]
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      root_hist=np.bincount(arr[:,0],minlength=17).tolist(),child_hist=np.bincount(arr[:,1],minlength=17).tolist(),
      descendant_left=int((arr[:,1]<arr[:,0]).sum()),same_dated_geometry=int((arr==st).all(1).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
