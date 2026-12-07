"""Minute chart at observed block boundaries; H1-396."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary
from research.token_grammar.arrivalspan_h1 import parse
from research.token_grammar.blockclock_h1 import design as coarse, check as coarse_check

PROTOCOL="b25d8213ff50063160e5188a9eb9816057242743"
PIN="92b0f7347fd67a95fe5bb7473534b1d7194ad509c21b6f51013cbf62ab7d5560"
H=tr.H1*1000

def design(o,ts,x,he,arrival):
    assert np.all(np.diff(arrival)>=0) and np.all(np.diff(he)>0)
    limit=o*1000-H
    idx=np.searchsorted(arrival,limit,side="right")-1
    i=np.maximum(idx,18)
    w=i[:,None]-np.arange(18,-1,-1)
    raw=arrival[w]; h=he[w]
    dd=np.diff(raw,axis=1)
    ok=(idx>=18)&(limit<=arrival[-1])&(limit-raw[:,-1]<=3*H)
    ok&=(np.diff(h,axis=1)==1).all(1)&(dd>=0).all(1)&(dd<=3*H).all(1)
    z=raw[:,::6]
    slots=(z-120_000)//60_000*60
    tail=slots[:,-1:]
    rounded=(slots[:,-1]-slots[:,0])//60
    equal=slots[:,:1]+(rounded[:,None]*np.arange(4)[None,:]//3)*60
    fixed=tail-np.arange(3,-1,-1)*tr.H1
    def values(t):
        p=np.clip(np.searchsorted(ts,t),0,len(ts)-1)
        return np.tanh(10*np.log(x[p[:,1:]]/x[p[:,:-1]])), (ts[p]==t).all(1)
    aa,av=values(slots);bb,bv=values(equal);cc,cv=values(fixed)
    ok&=av&bv&cv
    assert (slots[ok,-1]*1000<=limit[ok]).all()
    d=np.diff(z,axis=1); tot=d.sum(1,keepdims=True)
    age=np.divide(d,tot,out=np.zeros_like(d,dtype=float),where=tot>0)
    d2=np.diff(equal,axis=1);den=d2.sum(1,keepdims=True)
    eq=np.divide(d2,den,out=np.zeros_like(d2,dtype=float),where=den>0)
    out=dict(cross=np.c_[aa,age], wallfixed=np.c_[cc,np.full_like(age,1/3)],
             matchedspan=np.c_[bb,eq], duration=age)
    return out,ok,(np.diff(slots,axis=1)==0).sum(1)

def check():
    coarse_check()
    he=np.arange(100,134); arrivals=np.arange(8,42)*(H//4)
    t=np.arange(18*60)*60; x=np.exp(np.arange(18*60)*.0001)
    o=np.array([8*tr.H1])
    v,ok,_=design(o,t,x,he,arrivals);assert ok.all()
    cutoff=(7*tr.H1-120)
    assert not design(o,t[t!=cutoff],x[t!=cutoff],he,arrivals)[1].any()
    x[t>cutoff]*=3
    q,valid,_=design(o,t,x,he,arrivals);assert valid.all()
    for k in v: np.testing.assert_array_equal(v[k],q[k])

def run(out,cache):
    check()
    raw=cache.read_bytes(); assert sha256(raw).hexdigest()==PIN
    log,ambiguous=parse(raw); assert not ambiguous and len(log)==72693
    he=np.array(sorted(log)); aa=np.array([log[h] for h in he])
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    manifest=tr.validate_minute_sources(folder,Path("input-manifest.json"))
    mt,mx=read("M1",folder,60)
    old,okh,zerh=coarse(t-tr.H1,ht,hx[:,3],he,aa)
    obs,ok,zer=design(t-tr.H1,mt,mx[:,3],he,aa)
    obs["hourly"]=old["cross"]
    ok&=okh
    m=tr.month(t); pred={k:q.copy() for k in ("base",*obs)}; adj=np.zeros(len(t),bool)
    for d in np.unique(m):
        now=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<now-20*tr.H1); ev=ok&(m==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for key,z in obs.items(): pred[key][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           h1_sha256=tr.SOURCE,minute_pins=manifest,reference_sha256=ref,arrival_sha256=PIN,
           coverage=int(ok.sum()),adjustable=int(adj.sum()),months_adjusted=len(np.unique(m[adj])),
           zero_fragments_adjusted=int(zer[adj].sum()),hourly_zero_fragments=int(zerh[adj].sum()),
           pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:z[adj] for k,z in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
    print(json.dumps(r["pooled"]))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--cache",type=Path,required=True)
    a=p.parse_args()
    run(a.out,a.cache)
