"""H1-954 queue states of an open braided square."""
import json,sys
from itertools import combinations
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from functools import lru_cache
from collections import Counter
from research.trame_parallel.gram_braidsquare import track,naive

def live(w):
    candidates={()}
    hist=[]
    for j,c in enumerate(w,1):
        cand={q+(c,) for q in candidates if len(q)+1<=10-j}
        cand.update(q[1:] for q in candidates if q and q[0]==c)
        candidates=cand
        hist.append(frozenset(candidates))
    return hist

@lru_cache(maxsize=60000)
def row(w):
    def order(w):
        a=live(w);stats=np.array([[len(q),min(map(len,q),default=6),int(() in q)] for q in a],float)
        return tuple(np.r_[np.log1p(stats[4:9,0])/3,stats[4:9,1]/6,stats[4:9,2]])
    base=(1.,sum(w)/10,w.count(0)/10,w[0],w[-1],sum(a!=b for a,b in zip(w,w[1:]))/9)
    p=tuple(w[i] for i in [0,2,4,6,8,1,3,5,7,9])
    active=bool(live(w)[8])
    return {"front":base+order(w),"hist":base+(0.,)*15,
            "permuted":base+order(p),"gated":(float(active),)+base[1:]+order(w)}

def make(ts,rows,end):
    n=len(end); mat={k:np.zeros((n,21)) for k in ("front","hist","permuted","gated")};ok=np.zeros(n,bool)
    for i in range(0,n,2048):
        s=slice(i,i+2048)
        grid=end[s,None]-3600*np.arange(9,-1,-1)
        ix=np.minimum(np.searchsorted(ts,grid),len(ts)-1);p=rows[ix]
        o=p[:,:,0];c=p[:,:,3]
        ok[s]=(ts[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(o>0).all(1)&(c>0).all(1)
        ratio=np.divide(c,o,out=np.ones_like(o),where=o>0)
        sym=np.where(ratio<np.exp(-.0012),-1,np.where(ratio>np.exp(.0012),1,0))
        batch=[row(tuple(v)) for v in sym]
        for k,m in mat.items():m[s]=[v[k] for v in batch]
    return mat,ok

def check():
    from itertools import combinations
    w=np.random.default_rng(20261210).integers(-1,2,(256,10))
    for x in w:
        q=tuple(x);b=live(q)
        for j in range(1,len(q)+1):
            p=q[:j];expect=set()
            for k in range(j//2,j+1):
                for sub in combinations(range(j),k):
                    a=set(sub)
                    u=tuple(v for i,v in enumerate(p) if i in a)
                    v=tuple(v for i,v in enumerate(p) if i not in a)
                    if len(u)>=len(v) and u[:len(v)]==v and len(u)-len(v)<=10-j:expect.add(u[len(v):])
            assert b[j-1]==expect
        assert b[:7]==live(q[:7]+(1,)*3)[:7]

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
