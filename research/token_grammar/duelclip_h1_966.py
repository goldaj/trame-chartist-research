"""H1-966 clipped-memory duel grammar."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from functools import lru_cache

def duel(sign,m,cap=0,nul=False):
    previous=score=leader=last=0
    events=[]
    for i,(z,w) in enumerate(zip(sign,m,strict=True),1):
        if not z:continue
        if previous:
            x=previous*z*w
            score=x if nul else score+x
            if cap:score=max(-cap,min(cap,score))
        previous=z
        curr=(score>0)-(score<0)
        if curr:
            last=i
            if leader and curr!=leader:events.append((i,curr))
            leader=curr
    return events,score,last

@lru_cache(maxsize=90000)
def row(sign,m):
    ev,score,last=duel(sign,m);_,raw,_=duel(sign,(1,)*len(sign))
    r,_,rr=duel(sign,m,3)
    v,_,k=duel(sign,m,nul=True)
    basic=(1.,sum(sign)/8.,sum(x!=0 for x in sign)/8.,sum(m)/24.,score/24.,raw/8.)
    def desc(a,b):
        return (len(a)/8.,(a[0][0]/8. if a else 0.),(a[-1][1] if a else 0.),(8-b)/8.)
    return dict(front=(*basic,*desc(r,rr)),full=(*basic,*desc(ev,last)),one=(*basic,*desc(v,k)),
                simple=(*basic,0.,0.,0.,0.)),bool(r)

def make(t,rows,end):
    n=len(end); mat={k:np.zeros((n,10)) for k in ("front","simple","full","one")};ok=np.zeros(n,bool);active=np.zeros(n,bool)
    for i in range(0,n,2048):
        s=slice(i,i+2048)
        grid=end[s,None]-3600*np.arange(7,-1,-1)
        ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:4]
        ok[s]=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p>0).all((1,2))
        o,h,l,c=np.log(np.where(np.isfinite(p)&(p>0),p,1.0)).transpose(2,0,1)
        body=c-o
        w=1+(np.abs(body)>=.0018).astype(int)+(np.abs(body)>=.0045)
        for k,(sgn,m) in enumerate(zip(np.sign(body).astype(int).tolist(),w.tolist(),strict=True),i):
            arms,active[k]=row(tuple(sgn),tuple(m))
            for key,matr in mat.items():matr[k]=arms[key]
    return mat,ok,active

def check():
    a=(1,1,1,1,-1,1)
    w=(3,)*len(a)
    assert not duel(a,w)[0] and duel(a,w,3)[0]==[(6,-1)]
    assert [z for z in duel(a+(1,1,1),w+(3,3,3),3)[0] if z[0]<=len(a)]==[(6,-1)]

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
