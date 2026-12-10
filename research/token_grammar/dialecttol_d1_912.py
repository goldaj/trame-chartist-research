"""D1-912: local threshold gains even with errors."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="D1-912-preregistered"
from research.trame_parallel.valid_midnight_marker import check_midnight
W=10

from research.trame_parallel.valid_dialect_market import words
from research.trame_parallel.valid_dialect_tolerant import detect

def check():
    check_midnight(1577836800)
    a=np.array([[0,1,2,3]]);y=np.array([[False,True,False,True]]);z=np.array([[0,0,1,1]])
    x=detect(a,y,z)
    assert x[0,:,0].tolist()==[0,0,4]
    np.testing.assert_array_equal(x[:,2],detect(np.c_[a,0],np.c_[y,True],np.c_[z,1])[:,2])

def coords(a,y,z,events):
    i=np.arange(len(a));n=events[:,0];k=np.maximum(n-1,0);d=np.maximum(n,1)
    return np.c_[n/W,events[:,1]/W,(a.cumsum(1)[i,k]/d)/3,z.cumsum(1)[i,k]/d]*(n>0)[:,None]

def make(t,rows,end):
    a,y,z,ok=words(t,rows,end)
    alt=np.broadcast_to(np.arange(a.shape[1])[None,:]%2,a.shape)
    f=detect(a,y,z);q=detect(a,y,alt)
    m=np.c_[np.ones(len(a)),a.mean(1)/3,y.mean(1),z.mean(1),(a*y).mean(1)/3,(a*z).mean(1)/3]
    primary=coords(a,y,z,f[:,0])
    duration=primary.copy();duration[:,1:]=0
    data=dict(front=primary,without_majority=coords(a,y,z,f[:,1]),perfect=coords(a,y,z,f[:,2]),alt=coords(a,y,alt,q[:,0]),duration=duration,simple=np.zeros_like(primary))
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
