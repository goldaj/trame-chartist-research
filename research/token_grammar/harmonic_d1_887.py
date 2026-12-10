"""D1-887: transfer triple polynomial cancellation at daily UTC closures."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.trame_parallel.gram_harmonic_roots import first
from research.trame_parallel.valid_midnight_marker import check_midnight
PROTOCOL="D1-887-preregistered"
W=24

def clocks(s):
    n,w=s.shape;i=np.arange(w)[None,:]
    active=np.cumsum(s!=0,axis=1)
    total=np.cumsum(s,axis=1);time=np.cumsum(s*i,axis=1)
    par=np.cumsum(s*((-1)**i),axis=1)
    eventtime=np.cumsum(s*(active-1),axis=1)
    eventpar=np.cumsum(s*(1-2*((active-1)%2)),axis=1)
    gate=(active>=4)&(s!=0)&(total==0)
    return dict(front=gate&(time==0)&(par==0),simplecut=gate,
                moment=gate&(time==0),alternating=gate&(par==0),
                eventclock=gate&(eventtime==0)&(eventpar==0)),(total,time,par,active)

def check():
    check_midnight(1577836800)
    x=np.array([[-1,-1,1,1,0,1,1,-1,-1],[-1,-1,0,1,1,1,1,-1,-1]])
    a,_=clocks(x)
    for i,r in enumerate(x):
        got=tuple(mask[i].argmax()+1 if mask[i].any() else 0
            for mask in (a[k] for k in ("simplecut","moment","alternating","front")))
        assert got==first(r)
    assert a["front"][0,8] and a["simplecut"][0,3]
    assert not a["front"][1].any() and a["eventclock"][1].any()

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(W-1,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    o,h,l,c=np.log(np.where(np.isfinite(p[:,:,:4])&(p[:,:,:4]>0),p[:,:,:4],1.0)).transpose(2,0,1)
    body=c-o;s=np.sign(np.round(body,12)).astype(int)
    states,(total,time,par,active)=clocks(s)
    den=np.maximum(abs(body).sum(1),1e-12)
    m=np.c_[np.ones(len(end)),np.tanh(body.sum(1)/.1),np.tanh(abs(body).sum(1)/.1),
            total[:,-1]/W,time[:,-1]/W**2,par[:,-1]/W,active[:,-1]/W]
    out={}
    for k,b in states.items():
        hit=b.any(1);j=b.argmax(1);ii=np.arange(len(end))
        f=np.c_[(j+1)/W,s[ii,j],active[ii,j]/W,
                np.tanh(np.cumsum(body,axis=1)[ii,j]/.05)]
        out[k]=np.c_[m,f*hit[:,None]]
    out["simple"]=np.c_[m,np.zeros((len(end),4))]
    return out,ok,states["front"].any(1)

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
    # Training-only density matching, separately for short/long.
    denmatch={}
    for lab,trn in (("long",long),("short",short)):
        f=mat["front"][:,-4]>0;b=mat["simplecut"][:,-4]>0
        prob=float((trn&f).sum()/(trn&b).sum())
        mix=(ts//tr.DAY).astype(np.uint64);mix^=mix>>np.uint64(16);mix*=np.uint64(0x7feb352d);mix^=mix>>np.uint64(15)
        u=(mix&np.uint64(0xffffffff)).astype(float)/2**32
        matched=mat["simplecut"].copy();matched[u>=prob,-4:]=0
        denmatch[lab]=(matched,int((matched[ii,-4]>0).sum()),prob)
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=int(mon.sum())
        for label,train in (("long",long),("short",short)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    for lab,trn in (("long",long),("short",short)):
        z,_,_=denmatch[lab];pp["density_"+lab]=q.copy()
        mon=ok[ii];pp["density_"+lab][mon]=np.clip(q[mon]+.5*fit(z,yy,trn,ii[mon]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},density={k:v[1:] for k,v in denmatch.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
