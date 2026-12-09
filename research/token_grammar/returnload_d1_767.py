"""D1-767: first causal return with shorter duration but larger volume."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="02a3f0a5f286d7b690f39d8b41f7fe4cb1013f3b"
def barcut(close,vol,anchor,width,step,mode):
    n,w=close.shape
    d=close-anchor[:,None]
    pos=np.arange(w)[None,:]
    row=np.arange(n)
    def first(x):
        return np.where(x.any(1),x.argmax(1),w)
    go=first((abs(d)>=width[:,None]/2)&(width[:,None]>0))
    sign=np.sign(d[row,np.minimum(go,w-1)])
    ret=first((pos>go[:,None])&(d*sign[:,None]<=0))
    outtime=go+1;backtime=ret-go
    cum=vol.cumsum(1)
    outvol=cum[row,np.minimum(go,w-1)]
    total=cum[row,np.minimum(ret,w-1)]
    backvol=total-outvol
    hit=(ret<w)&(total>0)
    if mode!="plain":hit&=backtime<outtime
    if mode=="full":hit&=backvol>outvol
    z=np.c_[hit,(ret+1)*step,sign,backtime/(ret+1),np.divide(backvol,total,out=np.zeros(n),where=total>0)]
    z[~hit]=0
    return z


def forms(ts,x,end,step):
    modes=("full","duration","plain") if step==1 else ("full",)
    hits={k:np.zeros((len(end),5)) for k in modes}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(1499,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        raw=x[ix].reshape(-1,25,60//step,step,5)
        low=raw[:,:,:,:,2].min((2,3))
        high=raw[:,:,:,:,1].max((2,3))
        c=raw[:,:,:,-1,3]
        v=raw[:,:,:,:,4].sum(3)
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(raw).all((1,2,3,4))&(v>=0).all((1,2))
        for h in range(1,25):
            for mode in modes:
                z=barcut(c[:,h],v[:,h],c[:,h-1,-1],high[:,h-1]-low[:,h-1],step,mode)
                old=hits[mode][s];use=(old[:,0]==0)&(z[:,0]>0)
                z[:,1]=(z[:,1]+(h-1)*60)/1440
                old[use]=z[use]
    return hits,valid


def check():
    c=np.array([[11.,11.,12.,10.,11.]])
    v=np.array([[1.,1.,1.,5.,4.]])
    a=np.array([10.]);w=np.array([4.])
    z=barcut(c,v,a,w,1,"full")
    assert z[0,0]==1 and z[0,1]==4 and z[0,2]==1 and z[0,3]==.25 and z[0,4]==.625
    assert not barcut(c[:,:3],v[:,:3],a,w,1,"full")[0,0]
    v2=v.copy();v2[0,3]=3
    assert not barcut(c,v2,a,w,1,"full")[0,0]
    assert barcut(c,v2,a,w,1,"duration")[0,0]
    np.testing.assert_array_equal(z,barcut(c[:,:4],v[:,:4],a,w,1,"full"))

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-2*tr.DAY
    a,v=forms(mt,mx,end,1)
    a5,v5=forms(mt,mx,end,5)
    good=oo&v&v5
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    mat=dict(**a,coarse=a5["full"])
    for name,qx in mat.items():
        sel=ii[adj];closed=qx[sel,0]>0
        counts[name]=int(closed.sum());age[name]=float(24*np.mean(qx[sel,1][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            pp[k]=q.copy()
            if eligible.any() and c.any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,mean_close_hours=age,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
