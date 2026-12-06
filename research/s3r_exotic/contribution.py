"""CONTRIBUTION: decompose a frozen paired BA contrast by target amplitude."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.reckon import record

PROTOCOL="93467d7eba900ac53c5e0ffd956545187923d38a"


def groups(t,ts,p):
    origin=t-2*H1
    wanted=origin[:,None]+H1*np.arange(-20,2)
    ix=np.minimum(np.searchsorted(ts,wanted),len(ts)-1)
    np.testing.assert_array_equal(ts[ix],wanted)
    returns=1e4*np.diff(np.log(p[ix]),axis=1)
    past=np.maximum(.25,np.median(np.abs(returns[:,:20]),axis=1))
    ratio=np.abs(returns[:,20])/past
    return np.digitize(ratio,[.5,1.],right=True),p[ix[:,-1]]>p[ix[:,-2]]


def block(y,c,d,g):
    swing=(c.astype(int)-d.astype(int))*(2*y.astype(int)-1)
    return np.array([[swing[(g==k)&(y==b)].sum() for b in (False,True)] for k in range(3)]),np.array([(~y).sum(),y.sum()])


def summarize(delta,n):
    return .5*(delta/n[...,None,:]).sum(-1)


def check():
    y=np.array([True,False,True,False])
    c=np.array([True,False,True,True])
    d=np.array([False,True,True,False])
    g=np.array([0,1,1,2])
    z,n=block(y,c,d,g)
    np.testing.assert_array_equal(summarize(z,n),[.25,.25,-.25])
    np.testing.assert_array_equal(np.digitize([0,.5,1,np.nextafter(1.,2.)],[.5,1.],right=True),[0,0,1,2])
    ts=np.arange(40)*H1
    p=np.exp(np.cumsum(np.resize([.001,-.003,.005],len(ts))))
    t=np.array([25,26])*H1
    a,b=groups(t,ts,p)
    p[26:]*=41.
    z,v=groups(t,ts,p)
    np.testing.assert_array_equal(a,z)
    np.testing.assert_array_equal(b,v)


def run(folder,root,out):
    check()
    a,ha=record(root,54)
    b,hb=record(root,115)
    for k in ("t","y","prior","cut"):
        np.testing.assert_array_equal(a[k],b[k])
    t,y,pri=(a[k] for k in ("t","y","prior"))
    assert len(t)==43800 and np.all(t[:-1]<t[1:]) and t.max()<int(np.datetime64("2022","s").astype(int))
    c,d=a["cut"]>pri,b["min5"]>pri
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder)
    g,label=groups(t,ts,p)
    np.testing.assert_array_equal(y,label)
    m=month(t)
    months=np.unique(m)
    assert len(months)==60
    blocks=[block(y[m==k],c[m==k],d[m==k],g[m==k]) for k in months]
    z,n=(np.stack(v) for v in zip(*blocks))
    draws=np.random.default_rng(20261206).integers(len(months),size=(2000,len(months)))
    boot=summarize(z[draws].sum(1),n[draws].sum(1))
    contribution=summarize(z.sum(0),n.sum(0))
    cut,cut5=(float(ba(confusion(y,p,pri).sum(0))) for p in (a["cut"],b["min5"]))
    np.testing.assert_allclose(contribution.sum(),cut-cut5,rtol=0.,atol=1e-14)
    totals=[]
    for i,name in enumerate(("le_half","half_to_one","above_one")):
        v=g==i
        totals.append(dict(group=name,n=int(v.sum()),disagreement=int((v&(c!=d)).sum()),
                           contribution=float(contribution[i]),adjusted=np.quantile(boot[:,i],[.05/6,1-.05/6]).tolist()))
    payload=dict(n=len(t),differing=int((c!=d).sum()),n_months=len(months),strata=totals,cut=cut,cut5=cut5,
        protocol=PROTOCOL,source_sha256=SOURCE,upstream_content_sha256=[ha,hb],
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),numpy=np.__version__)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    print(json.dumps(payload,sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.data,a.root,a.out)
