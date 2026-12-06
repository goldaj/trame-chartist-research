"""PATHDECAY D1: score two frozen predictions along five horizons."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.anchormark_d1 import marks,record,assess
from research.s3r_d1.compass_d1 import DAY

PROTOCOL="8d368be8579a67768b9cbbb4bc19f3c839141a99"
HOURS=np.array([1,3,6,12,24])

def destinations(origin,ts,p):
    wanted=origin[:,None]+(HOURS-1)*H1
    j=np.minimum(np.searchsorted(ts,wanted),len(ts)-1)
    q=p[j]
    return q, np.all((ts[j]==wanted)&np.isfinite(q)&(q>0),axis=1)

def check():
    t=np.arange(73)*H1
    p=np.arange(1.,74.)
    origin=np.array([DAY])
    np.testing.assert_array_equal(destinations(origin,t,p)[0],[[25,27,30,36,48]])
    p2=p.copy()
    p2[48:]*=9.
    np.testing.assert_array_equal(destinations(origin,t,p)[0],destinations(origin,t,p2)[0])
    p2[24:]*=4.
    for a,b in zip(marks(origin,t,p),marks(origin,t,p2)):
        np.testing.assert_array_equal(a,b)
    keep=np.arange(len(t))!=26
    np.testing.assert_array_equal(destinations(origin,t[keep],p[keep])[1],[False])

def run(folder,root,out):
    check()
    a,ha=record(root,38)
    b,hb=record(root,39)
    for k in ("t","y","prior","additive"):
        np.testing.assert_array_equal(a[k],b[k])
    t,y,pri=(a[k] for k in ("t","y","prior"))
    assert len(t)==1826 and np.all(t[:-1]<t[1:]) and t.max()<int(np.datetime64("2022","s").astype(int))
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder)
    actual,median,ok0=marks(t-DAY,ts,p)
    q,ok1=destinations(t-DAY,ts,p)
    ok=ok0&ok1
    assert ok.all()
    np.testing.assert_array_equal(q[:,-1]>actual,y)
    mo=month(t[ok]); ms=np.unique(mo)
    assert len(ms)==60
    draws=np.random.default_rng(20261206).integers(len(ms),size=(2000,len(ms)))
    forecast={"full":a["additive"][ok],"censored":b["hours3"][ok]}
    prior=pri[ok]
    result={}
    for name,start in (("actual",actual),("median3",median)):
        rows={}
        gaps={}
        for i,k in enumerate(HOURS.tolist()):
            target=(q[:,i]>start)[ok]
            scores={s:assess(target,v,prior) for s,v in forecast.items()}
            boot={}
            for s,v in forecast.items():
                c=confusion(target,v,prior)
                bucket=np.array([c[mo==m].sum(0) for m in ms])
                boot[s]=ba(bucket[draws].sum(1))
            rows[k]=dict(scores=scores,gap=scores["full"]["bal_accuracy"]-scores["censored"]["bal_accuracy"],
                         fraction_different_canonical=float((target!=y[ok]).mean()))
            gaps[k]=boot["full"]-boot["censored"]
        change=gaps[24]-gaps[3]
        result[name]=dict(horizons=rows,change_24h_minus_3h=rows[24]["gap"]-rows[3]["gap"],
                          adjusted_interval=np.quantile(change,[.0125,.9875]).tolist())
    ref=json.loads((root/"daily44"/"metrics.json").read_text())["diagnostic"]
    for cand,label in (("actual","CC"),("median3","MC")):
        np.testing.assert_allclose(result[cand]["horizons"][24]["gap"],ref[label]["gap"],rtol=0,atol=1e-14)
    payload=dict(n=int(ok.sum()),protocol=PROTOCOL,source_sha256=SOURCE,upstream_content_sha256=[ha,hb],
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),numpy=np.__version__,result=result)
    out.mkdir(exist_ok=True,parents=True)
    (out/"metrics.json").write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.data,a.root,a.out)
