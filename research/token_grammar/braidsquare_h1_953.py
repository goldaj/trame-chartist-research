"""H1-953 first even prefix parsed as two equal subsequences."""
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

@lru_cache(maxsize=60000)
def row(w):
    paths={k:0 for k in ("braid","parity","alternating")}
    for n in (6,8,10):
        p=w[:n]; c=Counter(p)
        if len(c)<2:continue
        if not paths["parity"] and not any(q%2 for q in c.values()):paths["parity"]=n
        if not paths["alternating"] and p[::2]==p[1::2]:paths["alternating"]=n
        if not paths["braid"] and track(p):paths["braid"]=n
    def code(n):
        if not n:return (0.,0.,0.,0.)
        p=w[:n]
        return n/10,sum(p)/n,p.count(0)/n,sum(a!=b for a,b in zip(p,p[1:]))/(n-1)
    return {**{k:code(v) for k,v in paths.items()},
            "hist":(*code(paths["braid"])[:3],0.),"fixed":code(10)}

def make(ts,rows,end):
    n=len(end); mat={k:np.zeros((n,4)) for k in ("braid","parity","alternating","hist","fixed")};ok=np.zeros(n,bool)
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
    a=(0,0,1,0,1,0)
    b=(0,0,0,1,1,0)
    assert row(a+(-1,)*4)["braid"][0]==.6 and row(b+(-1,)*4)["braid"][0]!=.6
    assert row(b+(-1,)*4)["parity"][0]==.6
    w=np.random.default_rng(20261210).integers(-1,2,(512,10))
    for x in w:
        q=tuple(x)
        n=next((k for k in (6,8,10) if naive(q[:k])),0)
        assert row(q)["braid"][0]==n/10
        if n:assert row(q[:n]+(1,)*(10-n))["braid"]==row(q)["braid"]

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
    pp["cross"]=pp.pop("braid_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
