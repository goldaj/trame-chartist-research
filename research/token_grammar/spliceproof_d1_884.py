"""D1-884: causal resilience to loss of any two adjacent bodies."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.trame_parallel.valid_midnight_marker import check_midnight

PROTOCOL="D1-884-spliceproof"
def signature(body,mode):
    n,w=body.shape
    cs=np.cumsum(body,axis=1);size=np.cumsum(abs(body),axis=1)
    prev=np.zeros(n);valid0=np.zeros(n,bool);first=np.zeros((n,4))
    end=np.zeros(n);s=np.sign(np.round(cs,12))
    for k in range(2,w):
        t=cs[:,k]; sign=s[:,k]
        x=body[:,:k+1]
        if mode=="single":
            lost=x
        elif mode=="skip":
            lost=x[:,2:]+x[:,:-2]
        else:
            lost=x[:,1:]+x[:,:-1]
        projected=lost*sign[:,None]
        gap=(abs(t)-projected.max(1))/np.maximum(size[:,k],1e-12)
        robust=(gap>1e-10)&(sign!=0)
        if k>=3:
            hit=(first[:,0]==0)&(sign==prev)&(prev!=0)&(~valid0)&robust
            first[hit]=np.c_[np.full(n,(k+1)/24.),sign,gap,t/np.maximum(size[:,k],1e-12)][hit]
        prev=sign
        valid0=robust;end=gap
    return first,end

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(23,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    o,h,l,c=np.log(np.where(np.isfinite(p[:,:,:4])&(p[:,:,:4]>0),p[:,:,:4],1.0)).transpose(2,0,1)
    body=c-o
    sig={k:signature(body,k) for k in ("pair","single","skip")}
    den=np.maximum(abs(body).sum(1),1e-12)
    common=np.c_[np.ones(len(end)),np.tanh(body.sum(1)/.1),np.tanh(abs(body).sum(1)/.1),
                 body.sum(1)/den,np.sign(body).mean(1),*[sig[k][1] for k in sig]]
    a=sig["pair"][0]
    return dict(front=np.c_[common,a],simple=np.c_[common,np.zeros_like(a)],
        single=np.c_[common,sig["single"][0]],skip=np.c_[common,sig["skip"][0]]),ok,a[:,0]>0

def check():
    check_midnight(1577836800)
    x=np.array([[4.,4.,-5.,3.,5.,4.]])
    one,_=signature(x,"single");pair,_=signature(x,"pair")
    assert one[0,0]==4/24 and pair[0,0]==5/24
    np.testing.assert_array_equal(pair,signature(x[:,:5],"pair")[0])
    np.testing.assert_allclose(pair,signature(x*10,"pair")[0])
    assert not signature(np.array([[1.,-1.,1.,-1.]]),"pair")[0].any()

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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},pivot_days=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
