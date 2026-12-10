"""D1-869 transfer of LATTICEGATE to daily candles and two decoders."""
import json,sys
from itertools import combinations
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.token_grammar.lattice_h1_956 import pack
from research.token_grammar.hullalias_d1_868 import windows

def prototype(z,y,mask,idx):
    a=z[mask];v=y[mask]
    if min(v.sum(),(~v).sum())<20:return np.zeros(len(idx))
    scale=np.maximum(a.std(0),.25)
    c=np.array([a[~v].mean(0),a[v].mean(0)])
    norm=((z[idx,None,:]-c[None,:,:])/scale)**2
    return .1*np.tanh((norm[:,0].sum(1)-norm[:,1].sum(1))/2.)

def make(t,p,end):
    ds=t[t%tr.DAY==0]
    ii=np.minimum(np.searchsorted(t,ds[:,None]+3600*np.arange(24)),len(t)-1)
    g=(t[ii]==ds[:,None]+3600*np.arange(24)).all(1)&np.isfinite(p[ii]).all((1,2))&(p[ii,:4]>0).all((1,2))
    ix=np.minimum(np.searchsorted(ds,end[:,None]-tr.DAY*np.arange(8,0,-1)),len(ds)-1)
    ok=g[ix].all(1)&(ds[ix]==end[:,None]-tr.DAY*np.arange(8,0,-1)).all(1)
    x=windows(t,p,end)
    r=np.sqrt(24.)
    z=np.sign(x).astype(int)*((abs(x)>=.0008*r).astype(int)+(abs(x)>=.0025*r))
    f,b=pack(z)
    return f,ok,b

def check():
    x=np.array([[[2,1],[1,2],[-2,0],[0,0]]])
    a,b=pack(x);assert b[0] and a["lattice"][0,0]==.75 and not a["unit"][0,0]
    y=np.r_[np.zeros(20,bool),np.ones(20,bool)]
    z=np.array([[0.]]*20+[[1.]]*20)
    pred=prototype(z,y,np.ones(40,bool),np.array([0,20]));assert pred[0]<0<pred[1]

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
    mat,complete,extra=make(ht,hx,ts-2*tr.DAY);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.DAY;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=int(mon.sum())
        for label,train in (("long",long),("short",short)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
            key=name+"_prototype"
        pp[key]=q.copy()
        train=long&has
        if train.sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+prototype(z,yy,train,ii[mon]),0,1)
    pp["cross"]=pp.pop("lattice_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(before_unit=int(np.count_nonzero(extra[ii]&ok[ii])),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
