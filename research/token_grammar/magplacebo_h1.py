"""Lagged geomagnetic archive as an empirical negative-control channel."""
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar.magfreeze_h1 import load
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary

PROTOCOL="a0ccb3247f2bbc51d9e12963701d351bc7dbde2d"
WINDOW=3*tr.H1
DELAY=45*tr.DAY
START=int(datetime(2019,1,1,tzinfo=timezone.utc).timestamp())

def geom(o,k,lag=0):
    idx=(o-START-DELAY-lag)//WINDOW-1
    j=idx[:,None]-np.arange(7,-1,-1)
    w=k[np.clip(j,0,len(k)-1)]
    ok=(j[:,0]>=0)&(idx<len(k))&np.isfinite(w).all(1)
    w=np.where(ok[:,None],w,0)
    return np.c_[w[:,-1],w[:,-1]-w.mean(1)]/27,ok,idx

def check():
    end=START+8*WINDOW+DELAY
    t=np.array([end-1,end,end+1])
    k=np.arange(20,dtype=float)
    a,ok,j=geom(t,k)
    np.testing.assert_array_equal(ok,[False,True,True])
    np.testing.assert_array_equal(j,[6,7,7])
    k[8:]*=2
    np.testing.assert_array_equal(a,geom(t,k)[0])
    k[3]=np.nan
    assert not geom(t,k)[1].any()

def main(out):
    check()
    pins={}
    k=[]
    for year,path in [(2019,Path("exotic407/private/now.wdc"))]+[(yr,out.parent/"private"/f"now{yr}.wdc") for yr in (2020,2021)]:
        raw,series=load(path,year)
        pins[str(year)]=dict(sha256=sha256(raw).hexdigest(),slots=len(series),missing=series.count(None))
        if year==2019: assert pins["2019"]["sha256"]=="ae81f406e6ef0a7306933f00024894d3ca796e2eb35e0e076fcf560cb09e8fa5"
        k.extend(series)
    k=np.asarray(k,dtype=float)
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    o=t-tr.H1
    r,ok=tr.take(ht,hx[:,3],o,tr.H1,6)
    w=r.sum(1)/np.maximum(np.abs(r).sum(1),1e-14)
    w=w[:,None]
    x,g,j=geom(o,k)
    z,l,_=geom(o,k,7*tr.DAY)
    ok&=g&l
    modes=dict(geo=x,cross=np.c_[w,x,w*x],stale=np.c_[w,z,w*z],price=w)
    pred={key:q.copy() for key in ("base",*modes)}
    adj=np.zeros(len(t),bool)
    m=tr.month(t)
    for d in np.unique(m):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1); ev=ok&(m==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for key,z in modes.items():
            pred[key][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    correct=(q>p)==y
    repair={key:[int((~correct&((v>p)==y)).sum()),int((correct&((v>p)!=y)).sum())] for key,v in pred.items()}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,sources=pins,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                months=int(len(np.unique(m[adj]))),unique_slots=int(len(np.unique(j[adj]))),repairs_damages=repair,
                pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{key:v[adj] for key,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    main(Path(sys.argv[1]))
