"""Retrospective slow SOFR distribution, with date-only guard."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.repogap_h1 import LONG, EXPECTED, split, records

PROTOCOL="a241d121f8ee417b70a90df9c446671a2e4c7dd5"

def source(p):
    b=p.read_bytes();assert sha256(b).hexdigest()==LONG
    v,g=split(json.loads(b)["refRates"],EXPECTED)
    a=records(json.dumps({"refRates":v}))
    k={int(np.datetime64(d,"D").astype(int)):[r[2],r[-1]+r[0]-2*r[2]] for d,(r,_,_) in a.items()}
    for d in g:k[int(np.datetime64(d,"D").astype(int))]=[np.nan,np.nan]
    dt=np.array(sorted(k))
    assert len(dt)==937 and np.diff(dt).max()<=5
    return dt,np.array([k[i] for i in dt])

def design(o,t,x):
    def asof(delay):
        s=o//tr.DAY-6-delay
        ix=np.searchsorted(t,s,side="right")-1
        k=np.maximum(ix,10)
        v=x[k[:,None]-np.arange(11)]
        ok=(ix>=10)&(s<=t[-1])&np.isfinite(v).all((1,2))
        v=np.where(ok[:,None,None],v,0)
        return np.tanh((v[:,0,:]-np.median(v[:,1:,:],axis=1))/.1),ok,k
    q,a,i=asof(0);v,b,_=asof(7)
    roll=lambda r:np.c_[r,r[:,0]*r[:,1]]
    return dict(cross=roll(q),additive=q,median=q[:,:1],wings=q[:,1:],old=roll(v)),a&b,i

def check():
    tr.check()
    ts=np.arange(80)
    x=np.arange(len(ts),dtype=float)
    a=np.c_[x*x*.0001,x*.001]
    o=np.array([40*tr.DAY-1,40*tr.DAY])
    f,ok,k=design(o,ts,a);assert ok.all() and k.tolist()==[33,34]
    a[35:]*=19
    v,ok2,_=design(o,ts,a);assert ok2.all()
    for x in f:np.testing.assert_array_equal(f[x],v[x])
    a[30]=np.nan
    assert not design(o,ts,a)[1].any()

def main(out):
    check(); root=Path(".")
    dt,ref=tr.daily_record(root,38)
    t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    date,x=source(root/"daily321/private/sofr.body")
    obs,ok,ids=design(t-tr.DAY,date,x)
    m=tr.month(t); pred={k:q.copy() for k in ("base",*obs)}; adj=np.zeros(len(t),bool)
    for d in np.unique(m):
        now=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<now-20*tr.DAY); ev=ok&(m==d)
        if train.sum()<90 or np.unique(ids[train]).size<40 or not ev.any(): continue
        adj|=ev
        for key,z in obs.items(): pred[key][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                source_sha256=LONG,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                gap_days_max=int(np.diff(date).max()),distinct_adjusted_source_days=int(np.unique(ids[adj]).size),
                pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:z[adj] for k,z in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
    print(json.dumps(result["pooled"]))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    main(p.parse_args().out)
