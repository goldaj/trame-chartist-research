"""Daily fee share under actual and placebo block subsidy."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary

PROTOCOL="74559c77dbc9f7ff8d19754b4d5d245a3264030b"
PIN="d0f9aee7dd93223712a6800768f82b4eed24b716adcce0ac00421b47f4742d43"
START=int(np.datetime64("2016-11-23","D").astype(int))
END=int(np.datetime64("2021-12-29","D").astype(int))
HALVING=int(np.datetime64("2020-05-11","D").astype(int))
from research.token_grammar.wickchoir import read

def shares(d,blocks,fee):
    sub=np.where(d>HALVING,6.25,12.5)
    b=fee/(fee+blocks*sub)
    c=fee/(fee+blocks*12.5)
    b[d==HALVING]=np.nan;c[d==HALVING]=np.nan
    return np.c_[b,c]

def windows(o,start,a,p):
    ix=o//tr.DAY-start-4
    k=np.clip(ix,14,len(a)-1)
    r=a[k[:,None]-np.arange(15)]
    ok=(ix>=14)&(ix<len(a))&np.isfinite(r).all((1,2))
    r=np.where(ok[:,None,None],r,0)
    z=r[:,0,:]; med=np.median(r[:,1:,:],axis=1)
    an=np.tanh(np.log((z+1e-6)/(med+1e-6)))
    def rich(i):return np.c_[z[:,i],an[:,i],p,an[:,i]*p]
    return dict(cross=rich(0),price=p[:,None],fee=np.c_[z[:,0],an[:,0]],const=rich(1)),ok,ix

def check():
    tr.check()
    w=np.array([HALVING-1,HALVING,HALVING+1])
    a=shares(w,np.full(3,10),np.full(3,10.))
    assert np.isnan(a[1]).all() and a[2,0]>a[0,0] and a[2,1]==a[0,1]
    d=np.c_[np.arange(100)*.001,np.arange(100)*.001]
    ts=np.array([44*tr.DAY-1,44*tr.DAY])
    v,ok,ix=windows(ts,0,d,np.zeros(2))
    assert ok.all() and ix.tolist()==[39,40]
    d[41:]+=1
    z,q,_=windows(ts,0,d,np.zeros(2))
    for k in v: np.testing.assert_array_equal(v[k],z[k])
    d[31]=np.nan
    assert not windows(ts,0,d,np.zeros(2))[1].any()

def payload(root):
    raw=(root/"network_sources/btc_daily_2015_2021.json").read_bytes()
    assert sha256(raw).hexdigest()==PIN
    vals={}
    for row in json.loads(raw)["data"]:
        d=int(np.datetime64(row["time"][:10],"D").astype(int))
        if not START<=d<=END:continue
        assert row["asset"]=="btc" and d not in vals
        vals[d]=[int(row["BlkCnt"]),float(row["FeeTotNtv"])]
    d=np.arange(START,END+1); assert len(vals)==len(d)
    blocks,fee=np.asarray([vals[k] for k in d],dtype=float).T
    assert (blocks>0).all() and np.isfinite(fee).all() and (fee>=0).all()
    return shares(d,blocks,fee)

def main(out):
    check(); root=Path(".")
    dt,ref=tr.hourly(root,54)
    t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    x=payload(root)
    ht,hx=read("H1",root/"input",tr.H1)
    r,good=tr.take(ht,hx[:,3],t-tr.H1,tr.H1,24)
    obs,ok,ids=windows(t-tr.H1,START,x,np.tanh(10*r.sum(1)))
    ok&=good
    m=tr.month(t); pred={k:q.copy() for k in ("base",*obs)}; adj=np.zeros(len(t),bool)
    for d in np.unique(m):
        now=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<now-20*tr.H1); ev=ok&(m==d)
        if train.sum()<720 or np.unique(ids[train]).size<30 or not ev.any(): continue
        adj|=ev
        for key,z in obs.items(): pred[key][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                chain_source_sha256=PIN,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                distinct_adjusted_source_days=int(np.unique(ids[adj]).size),
                pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:z[adj] for k,z in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
    print(json.dumps(result["pooled"]))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    main(p.parse_args().out)
