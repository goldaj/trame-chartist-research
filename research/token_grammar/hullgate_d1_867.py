"""D1-867 strict two-axis enclosure of anchored cumulative candlestick path."""
import json,sys
from itertools import combinations
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

def score(x):
    n,w,_=x.shape
    times=np.zeros(n,int);box=np.zeros(n,int)
    sign=np.zeros(n,int)
    for k in range(2,w):
        o=x[:,k]
        p=x[:,:k+1]
        bb=(p.min(1)<0).all(1)&(p.max(1)>0).all(1)
        box[(box==0)&bb]=k+1
        for i,j in combinations(range(k),2):
            a=p[:,i];b=p[:,j]
            det=lambda a,b:a[:,0]*b[:,1]-a[:,1]*b[:,0]
            d,e,f=det(a,b),det(b,o),det(o,a)
            pos=(d>0)&(e>0)&(f>0);neg=(d<0)&(e<0)&(f<0)
            good=(times==0)&(pos|neg)
            times[good]=k+1;sign[good]=np.where(pos[good],1,-1)
    return times,box,sign

def make(t,p,end):
    ds=t[t%tr.DAY==0]
    ii=np.minimum(np.searchsorted(t,ds[:,None]+3600*np.arange(24)),len(t)-1)
    g=(t[ii]==ds[:,None]+3600*np.arange(24)).all(1)&np.isfinite(p[ii]).all((1,2))
    ix=np.minimum(np.searchsorted(ds,end[:,None]-tr.DAY*np.arange(8,0,-1)),len(ds)-1)
    o=p[ii[:,0],0][ix];c=p[ii[:,-1],3][ix]
    hi=p[ii,1].max(1)[ix];lo=p[ii,2].min(1)[ix]
    ok=g[ix].all(1)&(ds[ix]==end[:,None]-tr.DAY*np.arange(8,0,-1)).all(1)&(lo>0).all(1)&(o>0).all(1)&(c>0).all(1)&(hi>0).all(1)
    ln=lambda z:np.log(np.where(np.isfinite(z)&(z>0),z,1.))
    o,c,hi,lo=map(ln,(o,c,hi,lo))
    move=np.rint(10000*np.stack([c-o,hi-np.maximum(o,c)-np.minimum(o,c)+lo],2)).astype(np.int64)
    x=move.cumsum(1)
    a,b,s=score(x)
    def f(t,s,v):
        last=v[np.arange(len(t)),np.maximum(0,t-1)]/200
        return np.c_[t/8,s,np.tanh(last)]
    perm=move[:,[0,2,4,6,1,3,5,7]].cumsum(1)
    c,_,d=score(perm)
    return {"hull":f(a,s,x),"box":f(b,np.zeros(len(a)),x),
      "nosign":f(a,np.zeros(len(a)),x),"perm":f(c,d,perm),
      "fixed":f(np.full(len(a),8),np.zeros(len(a)),x)},ok

def check():
    x=np.array([[[-1,-1],[1,-1],[0,1]],[[-2,1],[1,-2],[-2,-2]]])
    a,b,s=score(x)
    assert a.tolist()==[3,0] and b.tolist()==[3,3] and s.tolist()==[1,0]
    assert score(np.concatenate([x,[[[7,7]],[[7,7]]]],1))[0][0]==3
    assert np.array_equal(score(5*x)[0],a)
    # Independent angular criterion for nondegenerate integer triangles.
    rng=np.random.default_rng(20261210)
    r=rng.integers(-20,21,(512,5,2));a,_,_=score(r)
    for row,answer in zip(r,a,strict=True):
        times=[]
        for k in range(2,len(row)):
            for idx in combinations(range(k),2):
                u=row[(*idx,k),:];angles=np.sort(np.arctan2(u[:,1],u[:,0]))
                if (u!=0).any(1).all() and max(np.diff(np.r_[angles,angles[0]+2*np.pi]))<np.pi-1e-10:
                    times.append(k+1)
        assert answer==min(times,default=0)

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
    mat,complete=make(ht,hx,ts-2*tr.DAY);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.DAY;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=int(mon.sum())
        for label,train in (("long",long),("short",short)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("hull_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
