"""Price path since eligible CFTC edition, prospective at each origin."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary
from research.s3r_exotic.cotmargin_h1_272 import source, arms, check_arms

PROTOCOL="5e25b15dafdb2e6d340248a39ce213a35fde4885"

def design(o,t,h,dt,rs,net):
    _,ok,ids=arms(o,np.zeros(len(o)),dt,rs,net)
    ids=np.maximum(ids,2)
    release=rs[0][ids]
    anchor=(release//tr.DAY)*tr.DAY
    i,j=(np.clip(np.searchsorted(t,z),0,len(t)-1) for z in (o,anchor))
    ok &= (t[i]==o)&(t[j]==anchor)&(release<=o)
    price=np.tanh(10*np.log(h[i]/h[j]))
    age=(o-release)/(14*tr.DAY)
    cur=net[ids]-net[ids-1]
    old=net[ids-1]-net[ids-2]
    all_z=dict(price=np.c_[age,price],cot=np.c_[age,cur],
               additive=np.c_[age,price,cur],cross=np.c_[age,price,cur,price*cur],
               old=np.c_[age,price,cur,price*old])
    return {k:np.where(ok[:,None],v,0) for k,v in all_z.items()},ok,ids

def check():
    tr.check()
    check_arms()
    d=tr.DAY
    dt=np.arange(6)*7*d
    a=dt+4*d
    n=np.arange(6)/20
    t=np.arange(45)*d
    h=np.exp(np.arange(45)/100)
    o=np.array([dt[3]+5*d])
    z,ok,_=design(o,t,h,dt,[a,a+d],n)
    assert ok.all()
    np.testing.assert_allclose(z["cross"][0,1],np.tanh(.1))
    h[t>o[0]]*=4
    n[-1]*=7
    z2,ok2,_=design(o,t,h,dt,[a,a+d],n)
    np.testing.assert_array_equal(ok,ok2)
    for k in z: np.testing.assert_array_equal(z[k],z2[k])

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    take=ht%tr.DAY==0
    d,r,n,pins=source(Path("."))
    obs,ok,ids=design(t-tr.DAY,ht[take],hx[take,3],d,r,n)
    m=tr.month(t); pred={k:q.copy() for k in ("base",*obs)}; adj=np.zeros(len(t),bool)
    for d in np.unique(m):
        now=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<now-20*tr.DAY); ev=ok&(m==d)
        if train.sum()<90 or np.unique(ids[train]).size<12 or not ev.any(): continue
        adj|=ev
        for key,z in obs.items(): pred[key][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,cot_source_pins=pins,coverage=int(ok.sum()),
                adjustable=int(adj.sum()),adjustable_editions=int(np.unique(ids[adj]).size),
                pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:z[adj] for k,z in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
    print(json.dumps(result["pooled"]))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    main(p.parse_args().out)
