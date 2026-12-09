"""D1-834: frozen two-vs-four-year route using past tokens, never MONITOR labels."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.orbitkey_d1_833 import forms,check
PROTOCOL="c94d0e0cd55910662750e4b3fb879b3fe1f20e4b"

def route(x,t,ok,early,recent,days=90,minimum=80):
    sd=np.maximum(.1,x[early|recent].std(0))
    a=x[early].mean(0);b=x[recent].mean(0)
    start=np.searchsorted(t,t-days*tr.DAY)
    current=np.arange(len(t))
    count=np.r_[0,np.cumsum(ok)]
    nn=count[current]-count[start]
    sum_=np.vstack((np.zeros((1,x.shape[1])),np.cumsum(np.where(ok[:,None],x,0),0)))
    z=(sum_[current]-sum_[start])/np.maximum(1,nn[:,None])
    d1=np.linalg.norm((z-a)/sd,axis=1)
    d2=np.linalg.norm((z-b)/sd,axis=1)
    ratio=abs(d1-d2)/np.maximum(1e-12,d1+d2)
    return d2<d1,ratio,nn>=minimum

def tests():
    check()
    t=np.arange(360)*tr.DAY
    x=np.r_[np.zeros((120,2)),np.ones((240,2))]
    a=t<100*tr.DAY;b=(t>=120*tr.DAY)&(t<220*tr.DAY)
    ok=np.ones(len(x),bool)
    z,s,k=route(x,t,ok,a,b)
    assert z[220] and k[220] and not z[100] and not k[50]
    x[250:]=-1
    r,d,q=route(x,t,ok,a,b)
    for left,right in ((z,r),(s,d),(k,q)):
        np.testing.assert_array_equal(left[:251],right[:251])

def run(out):
    tests();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    known,ok=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=known[:,-1]>known[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    frames,valid=forms(mt,mx,ts-2*tr.DAY);x=frames["full"]
    ok&=valid
    cutoff=stamp("2017-01-01")-20*tr.DAY
    start=stamp("2015-01-01")
    short=ok&(ts>=start)&(ts<cutoff);early=ok&(ts<start)
    closed=x[:,0]>0
    which,gap,window=route(x,ts,ok,early,short)
    ev=ok[ii]&window[ii];c=closed[ii]&ev
    assert (short&closed).sum()>=40 and (early&closed).sum()>=40
    pred={k:q.copy() for k in ("base","short","long")}
    for k,trn in (("short",short),("long",early|short)):
        pred[k][c]=np.clip(q[c]+.5*fit(x,yy,trn&closed,ii[c]),0,1)
    pred["average"]=(pred["short"]+pred["long"])/2
    pred["raw"]=np.where(which[ii],pred["short"],pred["long"])
    pred["cross"]=np.where(gap[ii]>=.1,pred["raw"],pred["average"])
    assert all(np.array_equal(v[~ev],q[~ev]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,
      n_short=int(short.sum()),n_early=int(early.sum()),closures=int(c.sum()),
      short_route=int((which[ii]&ev).sum()),closed_short_route=int((which[ii]&c).sum()),
      guarded_to_average=int(((gap[ii]<.1)&ev).sum()),
      closed_guarded_to_average=int(((gap[ii]<.1)&c).sum()),
      matched=summary(t[ev],y[ev],p[ev],{k:v[ev] for k,v in pred.items()}),pooled=summary(t,y,p,pred))
    np.savez_compressed(out/"private.npz",t=t,y=y,prior=p,support=ev,**pred)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
    run(out)
