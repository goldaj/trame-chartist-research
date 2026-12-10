"""H1-960 forecast from HALLMATCH partial deficits."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.trame_parallel.gram_hall_deficit import edges,maximum
from functools import lru_cache

@lru_cache(maxsize=90000)
def row(body,wick):
    a=[];b=[];c=[];z=[]
    for k in range(4,9):
        u,v,g=edges(body,wick,k)
        m=maximum(g)
        used=set()
        for row in g:
            j=next((x for x in row if x not in used),None)
            if j is not None:used.add(j)
        n=len(u)+len(v)
        bal=abs(len(u)-len(v))
        lone=sum(not r for r in g)+sum(all(j not in r for r in g) for j in v)
        a.append((n-2*m)/8.)
        b.extend((bal/8,lone/8,n/8))
        c.append((n-2*len(used))/8.)
        z.append(n>=4 and n==2*m)
    basic=(1.,sum(body)/24.,sum(abs(p) for p in body)/24.,sum(wick)/8.,*b)
    return dict(front=(*basic,*a),simple=(*basic,*([0.]*5)),greedy=(*basic,*c),
                gated=(float(not z[-1]),*basic[1:],*a),
                closed=(float(any(z)),*basic[1:],*a))

def make(t,rows,end):
    n=len(end); mat={k:np.zeros((n,24)) for k in ("front","simple","greedy","gated","closed")};ok=np.zeros(n,bool)
    for i in range(0,n,2048):
        s=slice(i,i+2048)
        grid=end[s,None]-3600*np.arange(7,-1,-1)
        ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:4]
        ok[s]=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p>0).all((1,2))
        o,h,l,c=np.log(np.where(np.isfinite(p)&(p>0),p,1.0)).transpose(2,0,1)
        b=c-o; w=(h-np.maximum(o,c))-(np.minimum(o,c)-l)
        body=np.sign(b).astype(int)*((abs(b)>=.0006).astype(int)+(abs(b)>=.0018)+(abs(b)>=.0045))
        wick=(w>0).astype(int)
        batch=[row(tuple(x),tuple(z)) for x,z in zip(body.tolist(),wick.tolist(),strict=True)]
        for k,m in mat.items():m[s]=[v[k] for v in batch]
    return mat,ok

def check():
    q=(-1,-1,-2,1,2,1,0,0);w=(1,0,1,0,1,0,0,0)
    z=row(q,w);assert z["front"][-1]==.25 and z["closed"][0]==0.
    assert z["simple"][-1]==0.
    # An added candle never enters the observed window.
    v=row(q[:8],w[:8]);assert v==z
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
