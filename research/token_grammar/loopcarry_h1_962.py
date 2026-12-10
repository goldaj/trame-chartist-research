"""H1-962 persistent loop erasure."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from functools import lru_cache

from collections import deque
from research.token_grammar.looperase_h1_961 import make as cold_make

def walk(body,fresh):
    mat=np.zeros((len(body),6)); lev=0; events=deque(); stack=[0]; where={0:0}
    for i,x in enumerate(body):
        if fresh[i]:
            stack=[0];where={0:0};lev=0;events.clear()
        if x:
            lev+=int(x)
            if lev in where:
                k=where[lev]
                tail=stack[k:]
                assert len(tail)>=2
                events.append((i,min(8,len(tail)-1),min(24,max(tail)-min(tail))))
                for e in tail[1:]:del where[e]
                del stack[k+1:]
            else:
                where[lev]=len(stack)
                stack.append(lev)
        while events and events[0][0]<=i-8:events.popleft()
        j,k,w=events[-1] if events else (i-8,0,0)
        tail=stack[-9:]
        mat[i]=len(events)/8,(8+j-i)/8,k/8,w/24,len(tail)/9,min(max(tail)-min(tail),24)/24
    return mat

def make(t,rows,end):
    cold,ok=cold_make(t,rows,end)
    p=rows[:,:4]
    valid=np.isfinite(p).all(1)&(p>0).all(1)
    o,h,l,c=np.log(np.where(np.isfinite(p)&(p>0),p,1.0)).T
    b=c-o
    body=np.sign(b).astype(int)*((abs(b)>=.0006).astype(int)+(abs(b)>=.0018)+(abs(b)>=.0045))
    fresh=np.r_[True,(np.diff(t)!=3600)|~valid[:-1]|~valid[1:]]
    feats=walk(np.where(valid,body,0),fresh)
    i=np.minimum(np.searchsorted(t,end),len(t)-1)
    lag_t=end-8*3600
    j=np.minimum(np.searchsorted(t,lag_t),len(t)-1)
    ok&=(t[i]==end)&(t[j]==lag_t)&valid[j]
    return dict(front=np.c_[cold["front"][:,:8],feats[i]], cold=cold["front"],
                simple=cold["simple"], lag=np.c_[cold["front"][:,:8],feats[j]]),ok

def check():
    w=np.array([1,1,-2,2,1,-1,2,-1])
    fresh=np.array([True,False,False,False,True,False,False,False])
    a=walk(w,fresh)
    assert np.array_equal(a[:6],walk(w[:6],fresh[:6]))
    assert np.array_equal(a[4:],walk(w[4:],fresh[4:]))

def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[ht>=stamp("2013-01-01")]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete=make(ht,hx,ts-3*tr.H1);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.H1;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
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
    pack=dict(h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
