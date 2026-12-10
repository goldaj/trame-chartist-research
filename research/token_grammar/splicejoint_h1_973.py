"""H1-973: joint resistance to removal of a single event and neighboring pair."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.token_grammar.spliceproof_d1_884 import signature
PROTOCOL="H1-973-local-freeze"

def both(body,mode):
    n,w=body.shape
    cs=np.cumsum(body,axis=1);size=np.cumsum(abs(body),axis=1)
    prev=np.zeros(n);rob0=np.zeros(n,bool);first=np.zeros((n,4))
    end=np.zeros(n)
    for k in range(2,w):
        t=cs[:,k]; s=np.sign(np.round(t,12));x=body[:,:k+1]
        one=np.max(x*s[:,None],axis=1)
        pair=np.max((x[:,:-1]+x[:,1:])*s[:,None],axis=1)
        limit=np.maximum(one,pair) if mode=="and" else np.minimum(one,pair)
        gap=(abs(t)-limit)/np.maximum(size[:,k],1e-12)
        robust=(s!=0)&(gap>1e-10)
        if k>=3:
            hit=(first[:,0]==0)&(s==prev)&(prev!=0)&(~rob0)&robust
            first[hit]=np.c_[np.full(n,(k+1)/24.),s,gap,t/np.maximum(size[:,k],1e-12)][hit]
        prev=s;rob0=robust;end=gap
    return first,end

def check():
    x=np.array([[4.,4.,-5.,3.,5.,4.]])
    joint,_=both(x,"and");either,_=both(x,"or")
    assert joint[0,0]==5/24 and either[0,0]==4/24
    np.testing.assert_array_equal(joint,both(x[:,:5],"and")[0])
    a=np.array([[4.,-2.,3.,-2.]])
    assert signature(a,"pair")[1][0]>0>signature(a,"single")[1][0]
    assert both(a,"and")[1][0]<0<both(a,"or")[1][0]

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(11,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    o,h,l,c=np.log(np.where(np.isfinite(p[:,:,:4])&(p[:,:,:4]>0),p[:,:,:4],1.0)).transpose(2,0,1)
    body=c-o
    sig={k:signature(body,k) for k in ("pair","single")}
    sig.update(front=both(body,"and"),either=both(body,"or"))
    den=np.maximum(abs(body).sum(1),1e-12)
    common=np.c_[np.ones(len(end)),np.tanh(body.sum(1)/.05),np.tanh(abs(body).sum(1)/.05),
             body.sum(1)/den,np.sign(body).mean(1),*[sig[k][1] for k in ("pair","single")]]
    mats={}
    for k,(b,_g) in sig.items():
        b[:,0]*=2
        mats[k]=np.c_[common,b]
    a=sig["front"][0]
    mats["simple"]=np.c_[common,np.zeros_like(a)]
    return mats,ok,a[:,0]>0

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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
