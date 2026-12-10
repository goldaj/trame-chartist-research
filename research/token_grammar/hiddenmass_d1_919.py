"""D1-919: hidden geometric mass."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="D1-919-preregistered"
from research.trame_parallel.valid_midnight_marker import check_midnight
W=7

from research.trame_parallel.valid_hidden_mass import cut,words

def check():
    check_midnight(1577836800)
    assert cut((2,1,1,0,0,0,0))==(4,4,4)
    assert cut((1,2,1,0,0,0,0))==(0,4,4)
    assert cut((1,1,1,1,1,1,1))==(0,0,0)

def coords(a,n):
    i=np.arange(len(a));k=np.maximum(n-1,0);d=np.maximum(n,1)
    return np.c_[n/W,a.cumsum(1)[i,k]/(2*d),(np.abs(a)==2).cumsum(1)[i,k]/d,(a>0).cumsum(1)[i,k]/d]*(n>0)[:,None]

def make(t,rows,end):
    s,ok=words(t,rows,end)
    a=np.array([1,-1,2,-2,0])[s]
    w=np.array([0,2,1,3,4])[s]
    f,pos,box=np.array([cut(tuple(row)) for row in w]).T
    m=np.c_[np.ones(len(a)),*[np.mean(a==x,axis=1) for x in (-2,-1,0,1,2)]]
    primary=coords(a,f)
    duration=primary.copy();duration[:,1:]=0
    data=dict(front=primary,alt=coords(a,box),matched=coords(a,box*(f>0)),positive=coords(a,pos),duration=duration,simple=np.zeros_like(primary))
    out={}
    for k,v in data.items():
        w=np.zeros((len(end),m.shape[1]+4));w[ok]=np.c_[m,v];out[k]=w
    return out,ok,out["front"][:,-4]>0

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
    mat,complete,active=make(ht,hx,ts-2*tr.DAY);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.DAY;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
