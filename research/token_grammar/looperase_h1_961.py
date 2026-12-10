"""H1-961 causal loop erasure."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from functools import lru_cache

@lru_cache(maxsize=90000)
def parse(body):
    stack=[0]
    level=0
    events=[]
    for i,x in enumerate(body,1):
        level+=x
        if x and level in stack:
            k=stack.index(level)
            events.append((i,len(stack)-k-1, max(stack[k:])-min(stack[k:])))
            stack=stack[:k+1]
        elif x:
            stack.append(level)
    return tuple(events),tuple(stack)

def feat(body):
    ev,path=parse(body)
    j,k,w=ev[-1] if ev else (0,0,0)
    return (len(ev)/8,j/8,k/8,w/24,len(path)/9,(max(path)-min(path))/24)

def make(t,rows,end):
    n=len(end); mat={k:np.zeros((n,14)) for k in ("front","simple","reverse")};ok=np.zeros(n,bool)
    for i in range(0,n,2048):
        s=slice(i,i+2048)
        grid=end[s,None]-3600*np.arange(7,-1,-1)
        ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:4]
        ok[s]=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p>0).all((1,2))
        o,h,l,c=np.log(np.where(np.isfinite(p)&(p>0),p,1.0)).transpose(2,0,1)
        b=c-o
        body=np.sign(b).astype(int)*((abs(b)>=.0006).astype(int)+(abs(b)>=.0018)+(abs(b)>=.0045))
        for k,r in enumerate(body.tolist(),i):
            u=tuple(r)
            basic=(1.,*(r.count(j)/8 for j in range(-3,4)))
            mat["front"][k]=(*basic,*feat(u))
            mat["reverse"][k]=(*basic,*feat(u[::-1]))
            mat["simple"][k]=(*basic,*([0.]*6))
    return mat,ok

def check():
    a=(1,1,-2,1,-1,1,1,1)
    b=(1,1,1,1,1,-2,-1,1)
    assert sorted(a)==sorted(b) and feat(a)!=feat(b)
    prefix,_=parse(a)
    for x in range(-3,4):
        ext,_=parse(a+(x,))
        assert tuple(e for e in ext if e[0]<=8)==prefix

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
