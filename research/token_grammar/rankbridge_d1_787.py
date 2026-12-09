"""D1-787: causal witness transfer between minute and five-minute ranks."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="d3c63a2288e5befc11165db7b6066be3f987a1ed"
from research.token_grammar.orderexchange_d1_786 import parts


def tape(ret,vol):
    sos=lambda x:np.argsort(np.argsort(x,axis=2,kind="stable"),axis=2,kind="stable")
    x=sos(ret);v=sos(vol)
    unique=lambda x:(np.diff(np.sort(x,axis=2),axis=2)>0).all(2)
    ok=(vol>0).all(2)&unique(ret)&unique(vol)
    hit=ok[:,1:]&ok[:,:-1]&(x[:,:-1]!=v[:,:-1]).any(2)&(x[:,:-1]==v[:,1:]).all(2)&(v[:,:-1]==x[:,1:]).all(2)
    xkey=x@np.array([9,3,1])
    sig=np.pad(np.where(hit,27*xkey[:,:-1]+xkey[:,1:],-1),((0,0),(1,0)),constant_values=-1)
    move=np.pad(np.sign(x[:,1:,2]-x[:,:-1,2]),((0,0),(1,0)))
    return sig,move,np.sign(ret[:,:,2])


def bridge(f,c,move,side,tm,tc,mode):
    n,w=c.shape;z=np.zeros((n,5))
    for j,k in enumerate(tc):
        hit=(c[:,j]>=0)&(z[:,0]==0)
        if not hit.any():continue
        delay=np.zeros(n)
        if mode!="coarse":
            use=(tm<=k)&(tm>=k-15) if mode!="lag" else (tm<k-15)&(tm>=k-30)
            ff=f[:,use];clock=tm[use]
            if not len(clock):continue
            yes=ff>=0
            if mode!="any":yes&=ff==c[:,j,None]
            hit&=yes.any(1)
            where=len(clock)-1-np.argmax(yes[:,::-1],axis=1)
            delay=(k-clock[where])/15
        z[hit]=np.c_[np.ones(n),np.full(n,k/360.),delay,move[:,j],side[:,j]][hit]
    return z


def check():
    f=np.array([[7,7,-1,7],[7,2,-1,7]])
    c=np.array([[7,8],[7,8]])
    y=np.ones((2,2))
    tm=np.array([12,18,27,33]);tc=np.array([30,45])
    out=bridge(f,c,y,y,tm,tc,"full")
    assert out[0,1]==30/360 and out[0,2]==12/15 and not out[1].any()
    assert bridge(f,c,y,y,tm,tc,"any")[1,0]==1
    assert bridge(f,c,y,y,tm,tc,"lag")[1,0]==1
    np.testing.assert_equal(out,bridge(f[:,:3],c,y,y,tm[:3],tc,"full"))


def forms(ts,x,end):
    hits={k:np.zeros((len(end),5)) for k in ("full","coarse","any","lag")}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(359,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix]
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(x0).all((1,2))
        fine=tape(*parts(x0,1))[0];c,m,d=tape(*parts(x0,5))
        tm=3*np.arange(1,fine.shape[1]+1);tc=15*np.arange(1,c.shape[1]+1)
        for k in hits:
            hits[k][s]=bridge(fine,c,m,d,tm,tc,k)
    return hits,valid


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
    a,v=forms(mt,mx,end)
    good=oo&v
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    train_emissions={}
    mat=a
    for name,qx in mat.items():
        sel=ii[adj];closed=qx[sel,0]>0
        counts[name]=int(closed.sum());age[name]=float(360*np.mean(qx[sel,1][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            pp[k]=q.copy();train_emissions[k]=int(eligible.sum())
            if eligible.sum()>=40 and c.any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,train_emissions=train_emissions,mean_close_minutes=age,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
