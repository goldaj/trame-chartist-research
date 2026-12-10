"""H1-970 certified volume separation."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.token_grammar.chronopivot_d1_880 import centres,describe,check

def certificate(body,v):
    wp=v*(body>0);wn=v*(body<0)
    n,k=body.shape
    pos=np.zeros((n,k));neg=pos.copy()
    for j in range(1,k):
        gap=np.arange(j,0,-1)
        pos[:,j]=pos[:,j-1]+wp[:,j]*(wn[:,:j]@gap)
        neg[:,j]=neg[:,j-1]+wn[:,j]*(wp[:,:j]@gap)
    tol=1e-12*(pos+neg)
    return (16*pos-36*neg>tol)|(16*neg-36*pos>tol)

def with_gate(a,b,flag):
    s=np.sign(np.round(a,10));v=np.sign(np.round(b,10))
    agree=(s==v)&(s!=0)
    closed=agree[:,:-1]&(s[:,1:]*v[:,1:]<0)&flag[:,:-1]&flag[:,1:]
    j=1+closed.argmax(1);hit=closed.any(1)
    idx=np.arange(len(a))
    dt=(np.arange(a.shape[1])[None,:]<j[:,None])
    v=np.c_[(j+1)/8.,s[idx,j],(a[idx,j]-b[idx,j])/8.,(agree&dt).sum(1)/8.]
    return v*hit[:,None],hit

def make(t,rows,end):
    n=len(end)
    grid=end[:,None]-tr.H1*np.arange(7,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    o,h,l,c=np.log(np.where(np.isfinite(p[:,:,:4])&(p[:,:,:4]>0),p[:,:,:4],1.0)).transpose(2,0,1)
    body=c-o;v=p[:,:,4]
    a=centres(body,abs(body));b=centres(body,v)
    u=centres(body,np.ones_like(v))
    vnet=(v*np.sign(body)).sum(1)
    common=np.c_[np.ones(n),np.tanh(body.sum(1)/.03),np.tanh(abs(body).sum(1)/.03),
                 a[:,-1]/8.,b[:,-1]/8.,u[:,-1]/8.,vnet/np.maximum(v.sum(1),1e-12)]
    main,active=with_gate(a,b,certificate(body,v))
    nominal=describe(a,b)[0]*np.array([3.,1.,3.,3.])
    margin=with_gate(a,b,abs(b)>=.25)[0]
    return dict(front=np.c_[common,main],simple=np.c_[common,np.zeros_like(main)],
                nominal=np.c_[common,nominal],margin=np.c_[common,margin]),ok,active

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
