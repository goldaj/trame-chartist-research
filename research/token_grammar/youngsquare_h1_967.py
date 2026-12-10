"""H1-967 causal row-insertion square."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from functools import lru_cache

from bisect import bisect_right

def tableaux(word):
    rows=[];shapes=[]
    for x in word:
        for r in rows:
            j=bisect_right(r,x)
            if j<len(r):r[j],x=x,r[j]
            else:r.append(x);break
        else:rows.append([x])
        shape=tuple(map(len,rows))
        assert all(a>=b for a,b in zip(shape,shape[1:]))
        shapes.append(shape)
    return shapes

@lru_cache(maxsize=90000)
def row(word):
    z=tableaux(word)
    def f(shapes,w,hook=False):
        first=[i for i,a in enumerate(shapes,1) if len(a)>1 and (a[0]>=2 if hook else a[1]>=2)]
        if not first:return (0.,0.,0.)
        j=first[0]
        return (j/8.,w[j-1]/3,len(first)/8.)
    end=z[-1]
    core=(1.,sum(word)/24,sum(abs(x) for x in word)/24.,end[0]/8.,len(end)/8.,
            (end[1]/8 if len(end)>1 else 0.),sum(x==0 for x in word)/8.)
    a=f(z,word)
    return dict(front=(*core,*a),hook=(*core,*f(z,word,True)),
                reverse=(*core,*f(tableaux(word[::-1]),word[::-1])),simple=(*core,0.,0.,0.)),bool(a[0])

def make(t,rows,end):
    n=len(end); mat={k:np.zeros((n,10)) for k in ("front","simple","hook","reverse")};ok=np.zeros(n,bool);active=np.zeros(n,bool)
    for i in range(0,n,2048):
        s=slice(i,i+2048)
        grid=end[s,None]-3600*np.arange(7,-1,-1)
        ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:4]
        ok[s]=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p>0).all((1,2))
        o,h,l,c=np.log(np.where(np.isfinite(p)&(p>0),p,1.0)).transpose(2,0,1)
        body=c-o;a=np.abs(body)
        signs=np.sign(body).astype(int)*((a>=.0006).astype(int)+(a>=.0018)+(a>=.0045))
        for k,r in enumerate(signs.tolist(),i):
            arms,active[k]=row(tuple(r))
            for key,matr in mat.items():matr[k]=arms[key]
    return mat,ok,active

def check():
    a=(2,3,0,1)
    b=(0,2,1,3)
    assert sorted(a)==sorted(b) and tableaux(a)[-1]==(2,2) and tableaux(b)[-1]==(3,1)
    assert tableaux(a+(-1,1))[:4]==tableaux(a)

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
    mat,complete,active=make(ht,hx,ts-3*tr.H1);ok=oo&complete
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
    pack=dict(closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
