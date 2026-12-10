"""D1-898: unique versus non-unique deadline matching."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="D1-898-preregistered"
W=24

from functools import lru_cache

def compatible(w,i,j,typed):
    return w[i]//3!=w[j]//3 and abs(i-j)<=3 and (not typed or abs(w[i]%3-w[j]%3)<=1)

from research.trame_parallel.valid_deadline_unique import classify
from research.token_grammar.deadlinematch_d1_897 import feat,check as check_previous
label=lru_cache(maxsize=131072)(classify)

def scan(w):
    a=b=c=0
    for k in range(4,len(w)+1,2):
        n=label(w[:k])
        if n and not a:a=k
        if n==1 and not b:b=k
        if n==2 and not c:c=k
        if a and b and c:break
    return a,b,c

def check():
    check_previous()
    w=(0,0,3,4,3,0,2,3)
    assert scan(w)==(4,8,4)
    assert scan(w+(5,5))[1]==scan(w)[1]
    assert scan((0,0,3,3,0,0,0,0))==(4,0,4)

def encode(x,lag):
    out=np.zeros((len(x),4,4))
    for j,(z,re) in enumerate(zip(x,lag)):
        w=tuple(map(int,z));b=tuple(map(int,re))
        for i,k in enumerate(scan(w)):out[j,i]=feat(w,k)
        kk=next((k for k in range(4,len(b)+1,2) if label(b[:k])==1),0)
        out[j,3]=feat(b,kk)
    return out

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(W,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    o,h,l,c=np.log(np.where(np.isfinite(p[:,:,:4])&(p[:,:,:4]>0),p[:,:,:4],1.0)).transpose(2,0,1)
    body=c-o; amp=np.digitize(abs(body),[.0015,.005]);sgn=3*(body[:,1:]>0)
    x=sgn+amp[:,1:];lag=sgn+amp[:,:-1]
    f=encode(x,lag)
    z=body[:,1:]
    m=np.c_[np.ones(len(end)),np.tanh(z.sum(1)/.05),np.tanh(abs(z).sum(1)/.05),
            (x>=3).mean(1),(x%3==0).mean(1),(x%3==2).mean(1)]
    duration=f[:,1].copy();duration[:,1:]=0
    return dict(front=np.c_[m,f[:,1]],exist=np.c_[m,f[:,0]],multiple=np.c_[m,f[:,2]],lag=np.c_[m,f[:,3]],
        duration=np.c_[m,duration],simple=np.c_[m,np.zeros_like(duration)]),ok,f[:,1,0]>0

def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(ht,hx,ts-2*tr.DAY);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.DAY;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=int(mon.sum())
        for label,train in (("long",long),("short",short)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
