"""D1-240: frozen-prediction circular-label falsification diagnostic."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.s3r_d1.anchormark_d1 import record
from research.s3r_d1.compass_d1 import END
PROTOCOL="b246a97c03a6a015f55ebc1e023c91a6a2c502bd"
NAMES=("loopspool","kite","phrasebook","codegain","softedge","amphead","isobars","coastline","nestedkite","sieveflow")

def scoring(y,p):
    return .5*(p[:,y].mean(1)+(~p[:,~y]).mean(1))

def rotated(y,groups,rng):
    z=y.copy()
    for ix in groups:
        offsets=np.arange(14,len(ix)-13,7)
        z[ix]=np.roll(y[ix],int(rng.choice(offsets)))
    return z

def check():
    y=np.zeros(49,dtype=bool); y[5:9]=True
    groups=[np.arange(len(y))]
    a=rotated(y,groups,np.random.default_rng(7))
    assert a.sum()==y.sum() and not np.array_equal(a,y)
    p=np.array([y,~y])
    np.testing.assert_array_equal(scoring(y,p),[1.,0.])

def run(root,out):
    check()
    r,pin=record(root,38)
    t,y,prior,base=(r[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<END
    p=[base>prior]; deps={}
    for i,k in enumerate(NAMES,230):
        a,s=record(root,i)
        for key,data in (("t",t),("y",y),("prior",prior),("additive",base)):
            np.testing.assert_array_equal(a[key],data)
        deps[str(i)]=s
        p.append(a[k]>prior)
    p=np.array(p)
    yr=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    groups=[np.flatnonzero(yr==i) for i in range(2017,2022)]
    obs=scoring(y,p)
    rng=np.random.default_rng(240)
    cnt=[]
    for i in range(499):
        z=rotated(y,groups,rng)
        assert z.sum()==y.sum()
        cnt.append(scoring(z,p))
    v=np.array(cnt)
    maxscore=v.max(1)
    maxgain=(v[:,1:]-v[:,:1]).max(1)
    get=lambda x:np.quantile(x,[.05,.5,.95,.99]).tolist()
    o=dict(protocol=PROTOCOL,reference_hash=pin,archive_pins=deps,observed=dict(zip(("twin",*NAMES),obs)),
           n=len(t),iterations=len(v),twin_null_q=get(v[:,0]),family_max_score_q=get(maxscore),family_max_gain_q=get(maxgain),
           family_null_meets_observed_score=int((maxscore>=obs.max()).sum()),
           family_null_meets_observed_gain=int((maxgain>=(obs[1:]-obs[0]).max()).sum()),
           twin_null_meets_observed=int((v[:,0]>=obs[0]).sum()),trained=False,
           implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(o,indent=2,sort_keys=True)+"\n")
    print(json.dumps({k:v for k,v in o.items() if k!="archive_pins"},sort_keys=True))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.root,a.out)
