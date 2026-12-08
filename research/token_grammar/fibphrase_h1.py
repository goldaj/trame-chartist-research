"""Successive 3/2/3/5-hour extensions, with a causal transplanted schedule."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="2a3935f082d94d0c1e9be9b0f3da47268f42b9f8"
N=26

def cuts(s):
    lengths=(3,5,8,13);cl=[];start=0;stage=0;ref=0;prior=0
    for end in range(1,len(s)+1):
        age=end-start
        if age!=lengths[stage]:continue
        if stage==0:ref=np.sign(sum(s[start:end]))
        pos=max(start+1,start+prior)
        extra=np.sign(sum(s[pos:end]))
        if stage==len(lengths)-1 or ref*extra<=0:
            cl.append(end);start=end;stage=0;ref=0;prior=0
        else:stage+=1;prior=age
    return cl

def form(r,cl):
    end=cl[-1] if cl else 0
    start=cl[-2] if len(cl)>1 else 0
    closed=r[start:end]
    tail=r[end:]
    return [len(cl)/N,(end-start)/13,np.sign(closed.sum()),
            len(tail)/13,np.sign(tail.sum())]

def fetch(t,x,o):
    h=o[:,None]-np.arange(N,0,-1)*tr.H1
    i=np.minimum(np.searchsorted(t,h),len(t)-1)
    r=np.round(np.log(x[i,3]/x[i,0]),12)
    return r,(t[i]==h).all(1)

def check():
    a=np.r_[np.ones(8),-np.ones(5)];b=a.copy();b[[2,12]]=b[[12,2]]
    assert sorted(a)==sorted(b) and cuts(a)!=cuts(b)
    assert cuts(a)==[13]
    c=np.r_[a,b]
    assert cuts(c)[:len(cuts(a))]==cuts(a)
    t=np.arange(40)*tr.H1;x=np.ones((40,5));o=t[[35]]
    r,ok=fetch(t,x,o);x[35:,3]*=2;s,good=fetch(t,x,o)
    assert ok.all() and good.all();np.testing.assert_equal(r,s)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);o=t-tr.H1
    r,a=fetch(ht,hx,o);old,b=fetch(ht,hx,o-168*tr.H1);ok=a&b
    actual=list(map(cuts,np.sign(r)));aux=list(map(cuts,np.sign(old)))
    x=np.array([form(u,k) for u,k in zip(r,actual)])
    w=np.array([form(u,k) for u,k in zip(r,aux)])
    f=np.array([form(u,list(range(5,N+1,5))) for u in r])
    den=np.maximum(np.median(abs(r),1),1e-14)
    m=np.c_[np.sign(r).mean(1),np.sign(r[:,-1]),np.clip(abs(r).mean(1)/den,0,4)/4]
    obs=dict(cross=np.c_[m,x],fixed=np.c_[m,f],stale=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for kn,v in obs.items(): pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    records={}
    for key,z in (("current",actual),("stale",aux)):
        lengths=[h-j for i in np.flatnonzero(adj) for j,h in zip([0]+z[i],z[i])]
        vals=np.bincount(lengths,minlength=14)
        records[key]={str(n):int(vals[n]) for n in (3,5,8,13)}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      closed_lengths=records,open_origins=int((adj&(x[:,3]>0)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
