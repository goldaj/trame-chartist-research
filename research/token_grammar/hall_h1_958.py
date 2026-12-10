"""H1-958 matching cancellation of opposite candlesticks."""
import json,sys
from itertools import combinations
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from itertools import permutations,combinations

def graph(body,wick,k,mode):
    up=[i for i in range(k) if body[i]>0];dn=[i for i in range(k) if body[i]<0]
    if len(up)!=len(dn) or len(up)<2:return (),()
    return tuple(up),tuple(tuple(j for j in dn if abs(i-j)<=4
        and (mode=="time" or abs(abs(body[i])-abs(body[j]))<=1)
        and (mode!="full" or wick[i]==wick[j])) for i in up)

def closure(body,wick,mode):
    for k in range(4,len(body)+1):
        up,g=graph(body,wick,k,mode)
        if up and any(all(j in v for j,v in zip(z,g)) for z in permutations(sorted(set(j for v in g for j in v)),len(up))):
            return k
    return 0

def row(body,wick):
    a=closure(body,wick,"full");b=closure(body,wick,"size");c=closure(body,wick,"time")
    h=next((k for k in range(4,len(body)+1) if sum(v>0 for v in body[:k])==sum(v<0 for v in body[:k])>=2),0)
    def f(k):
        if not k:return (0.,0.,0.,0.)
        x=body[:k];z=wick[:k]
        return (k/8.,sum(x)/24.,sum(abs(p) for p in x)/24.,sum(z)/8.)
    z=dict(full=f(a),size=f(b),time=f(c),balance=f(h),fixed=f(len(body)))
    z["full_matched"]=f(a if b else 0)
    z["size_matched"]=f(b if a else 0)
    return z

def make(t,rows,end):
    n=len(end); mat={k:np.zeros((n,4)) for k in ("full","size","time","balance","fixed","full_matched","size_matched")};ok=np.zeros(n,bool)
    for i in range(0,n,2048):
        s=slice(i,i+2048)
        grid=end[s,None]-3600*np.arange(7,-1,-1)
        ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:4]
        ok[s]=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p>0).all((1,2))
        o,h,l,c=np.log(np.where(np.isfinite(p)&(p>0),p,1.0)).transpose(2,0,1)
        b=c-o; w=(h-np.maximum(o,c))-(np.minimum(o,c)-l)
        body=np.sign(b).astype(int)*((abs(b)>=.0006).astype(int)+(abs(b)>=.0018)+(abs(b)>=.0045))
        wick=(w>0).astype(int)
        batch=[row(x,z) for x,z in zip(body.tolist(),wick.tolist(),strict=True)]
        for k,m in mat.items():m[s]=[v[k] for v in batch]
    return mat,ok

def check():
    a=(1,3,-1,-3)
    assert closure(a,(0,1,0,1),"full")==4
    assert closure(a,(0,1,1,0),"full")==0
    assert closure(a,(0,1,1,0),"size")==4
    assert closure(a+(-1,-1),(0,1,0,1,1,1),"full")==4
    rng=np.random.default_rng(20261210)
    for b,w in zip(rng.integers(-3,4,(512,8)),rng.integers(0,2,(512,8)),strict=True):
        h=[]
        for k in range(4,9):
            u,g=graph(b,w,k,"full")
            if u and all(len(set().union(*(set(g[i]) for i in ids)))>=m
                    for m in range(1,len(u)+1) for ids in combinations(range(len(u)),m)):
                h.append(k)
        assert closure(b,w,"full")==min(h,default=0)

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
    pp["cross"]=pp.pop("full_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
