"""H1-956 stopping on lattice primitivity."""
import json,sys
from itertools import combinations
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.trame_parallel.gram_latticegate import cuts
def signature(v):
    n,w,_=v.shape;g=np.zeros(n,int);first=np.zeros((n,3),int)
    best=np.ones(n,int)*9
    for j in range(1,w):
        d=np.abs(v[:,[j],0]*v[:,:j,1]-v[:,[j],1]*v[:,:j,0])
        g=np.gcd(g,np.gcd.reduce(d,axis=1))
        best=np.minimum(best,np.where(d>0,d,9).min(1))
        at=np.column_stack([g==1,best==1,best<9])&(first==0)
        first[at]=j+1
    return first

def pack(v):
    f=signature(v);n,w,_=v.shape;z={}
    for name,l in (("lattice",f[:,0]),("unit",f[:,1]),("rank",f[:,2]),("fixed",np.full(n,w))):
        pref=np.arange(w)[None,:]<l[:,None]
        trend=(v*pref[:,:,None]).sum(1)/w
        z[name]=np.c_[l/w,trend,(np.abs(v)*pref[:,:,None]).sum((1,2))/(4*w)]
    z["lattice_matched"]=z["lattice"].copy()
    z["lattice_matched"][f[:,1]==0,0]=0
    z["unit_matched"]=z["unit"].copy()
    z["unit_matched"][f[:,0]==0,0]=0
    return z,(f[:,0]>0)&((f[:,1]==0)|(f[:,0]<f[:,1]))

def make(t,rows,end):
    n=len(end); mat={k:np.zeros((n,4)) for k in ("lattice","unit","rank","fixed","lattice_matched","unit_matched")}
    ok=np.zeros(n,bool);extra=np.zeros(n,bool)
    for i in range(0,n,2048):
        s=slice(i,i+2048)
        grid=end[s,None]-3600*np.arange(7,-1,-1)
        ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:4]
        ok[s]=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p>0).all((1,2))
        o,h,l,c=np.log(np.where(np.isfinite(p)&(p>0),p,1.0)).transpose(2,0,1)
        q=np.stack([c-o,(h-np.maximum(o,c))-(np.minimum(o,c)-l)],2)
        v=np.sign(q).astype(int)*((abs(q)>=.0008).astype(int)+(abs(q)>=.0025))
        r,v=pack(v);extra[s]=v
        for k,a in r.items():mat[k][s]=a
    return mat,ok,extra

def check():
    rng=np.random.default_rng(20261210)
    r=rng.integers(-2,3,(512,8,2))
    case=np.array([[[2,1],[1,2],[-2,0]]])
    assert signature(case).tolist()==[[3,0,2]]
    q=signature(r)
    for w,f in zip(r,q,strict=True):
        assert tuple(f)==cuts(w.tolist())
        if f[0]:assert signature(w[None,:f[0]])[0,0]==f[0]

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
    mat,complete,extra=make(ht,hx,ts-3*tr.H1);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.H1;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=int(mon.sum())
        for label,train in (("long",long),("short",short)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("lattice_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(before_unit=int(np.count_nonzero(extra[ii]&ok[ii])),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
