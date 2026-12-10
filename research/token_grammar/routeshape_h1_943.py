"""Causal persistent route on the hourly tape; do not reparse at each origin."""
import json,sys
from itertools import product
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.trame_parallel.gram_routeshape import words

PROTOCOL="e9556a09f6e64943d7606cc2a3c3706118416563066110c201409ca3b790325f"
def parse(x,policy,noise=None,p=0.):
    out=[];closed=[]
    start=0;last=0;n=0;route=None
    for i,c in enumerate(x):
        if route is None:
            if policy=="adapt":route=len(closed)>=2 and closed[-2]==closed[-1]
            elif policy=="clock":route=bool(len(out)%2)
            elif policy=="random":route=noise[i]<p
            else:route=policy=="break"
        hit=bool(c and last and ((c!=last)==route))
        if c:n+=1;last=c
        age=i-start+1
        if hit or age>=6:
            if hit:closed.append(last)
            out.append((start,i,int(route),int(hit),last,n,*([0,0]+closed)[-2:]))
            start=i+1;last=0;n=0;route=None
    return out

def stream(t,x,policy,noise=None,p=0.):
    n=len(x);f=np.zeros((n,8));on=np.zeros(n,bool);events=[]
    cuts=np.r_[0,np.flatnonzero(np.diff(t)!=tr.H1)+1,n]
    for a,b in zip(cuts,cuts[1:]):
        seq=parse(x[a:b],policy,noise[a:b] if noise is not None else None,p)
        for i,(l,r,mode,hit,s,count,a1,a2) in enumerate(seq):
            stop=a+(seq[i+1][1] if i+1<len(seq) else b-a)
            ix=np.arange(a+r,stop)
            w=r-l+1
            f[ix]=np.c_[np.full(len(ix),hit),(ix-a-r)/6,np.full(len(ix),w/6),np.full(len(ix),mode),
                         np.full(len(ix),s),np.full(len(ix),count/w),np.full(len(ix),a1),np.full(len(ix),a2)]
            on[ix]=True
            events.append((a+l,a+r,mode,hit,w))
    return f,on,np.array(events)

def check():
    for seq in product((-1,0,1),repeat=6):
        for m in ("adapt","clock","echo","break"):
            assert tuple(x[:6] for x in parse(seq,m))==words(seq,m)
    x=np.array([1,1,-1,-1,0,1,1,-1,-1,1,1,1])
    h=np.arange(len(x))*tr.H1
    a,ok,_=stream(h,x,"adapt");b,bok,_=stream(h[:-2],x[:-2],"adapt")
    np.testing.assert_array_equal(a[:-2],b);np.testing.assert_array_equal(ok[:-2],bok)
    h[7:]+=tr.H1
    a,ok,_=stream(h,x,"adapt")
    assert not ok[7]

def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    z=ht>=stamp("2013-01-01");ht,hx=ht[z],hx[z]
    symbol=np.sign(hx[:,3]-hx[:,0]).astype(int)
    # Taking differences at the same timestamps gives the exact label contract.
    old,oo=gather(ht,np.log(hx[:,3]),ht,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ht,t)
    assert np.array_equal(ht[ii],t) and np.array_equal(yy[ii],y)
    end=ht-3*tr.H1
    e=np.maximum(0,np.searchsorted(ht,end,"right")-1)
    valid=(ht[e]==end)&oo
    cut=stamp("2017-01-01")-20*tr.H1
    results={k:stream(ht,symbol,k) for k in ("adapt","echo","break","clock")}
    ev=results["adapt"][2]
    p0=float(ev[ht[ev[:,1]]<cut,2].mean())
    rng=np.random.default_rng(20261210)
    results["random"]=stream(ht,symbol,"random",rng.random(len(ht)),p0)
    x,on,b=results["adapt"];m=x.copy();m[:,3:]=0
    results["duration"]=(m,on,b)
    ok=valid.copy()
    for x,on,b in results.values():ok&=on[e]
    train=ok&(ht<cut);short=train&(ht>=stamp("2015-01-01"));keep=ok[ii]
    assert train.sum()>25000 and keep.sum()>43000
    pp={"base":q.copy()};diag={}
    for name,(x,_,b) in results.items():
        seen=(ht[b[:,1]]>=t.min())&(ht[b[:,1]]<=t.max())
        diag[name]=dict(unique_events=int(seen.sum()),true_words=int(b[seen,3].sum()),censored=int((1-b[seen,3]).sum()),
                        mean_duration=float(b[seen,4].mean()),break_fraction=float(b[seen,2].mean()))
        for label,g in (("long",train),("short",short)):
            k="cross" if name=="adapt" and label=="long" else f"{name}_{label}"
            pp[k]=q.copy();pp[k][keep]=np.clip(q[keep]+.5*fit(x[e],yy,g,ii[keep]),0,1)
    result=dict(h1_sha256=tr.SOURCE,reference_sha256=base,protocol_sha256=PROTOCOL,coverage=int(keep.sum()),
                random_train_break_fraction=p0,diagnostics=diag,pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=keep,**pp)
if __name__=="__main__":run(Path(sys.argv[1]))
