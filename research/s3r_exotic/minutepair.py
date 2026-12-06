"""Frozen CUT with causal minute-return contrasts across two spot venues."""
import argparse
import csv
from datetime import datetime
import gzip
from hashlib import sha1,sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.basiscorr_h1 import overlay
from research.s3r_exotic.binancemark import minutes,MONTHS,DAY
from research.s3r_exotic.binance_full import time_month,next_month
from research.s3r_exotic.dr8 import H1,ba,confusion
from research.s3r_exotic.reckon import record

PROTOCOL="8405262fbcdc84d3f88b85d6419692ba1ea87789"
CONTROLS=("cut","self_lag","pair_lag")
HORIZONS=(5,15,30)

def bitstamp(data, manifest, m):
    lo,hi=time_month(m),time_month(next_month(m))
    yr=m[:4]
    file=data/f"BTCUSD_bitstamp_1min_{yr}.csv.gz"
    pin=next(f for f in manifest["files"] if f["id"]==f"minute_{yr}")
    raw=file.read_bytes()
    sig=sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()
    assert len(raw)==pin["size_bytes"] and sig==pin["git_blob_sha1"]
    closes={}
    last=lo
    with gzip.open(file,"rt",encoding="utf-8",newline="") as stream:
        r=csv.reader(stream)
        assert next(r)[:6]==["datetime_utc","open","high","low","close","volume"]
        for row in r:
            if row[0][:7]>m:
                break
            if row[0][:7]!=m:
                continue
            assert row[0].endswith("+00:00")
            s=int(datetime.fromisoformat(row[0]).timestamp())
            assert s%60==0 and lo<=s<hi and s+60>last
            last=s+60
            p,v=float(row[4]),float(row[5])
            if p>0 and v>0 and np.isfinite(p) and np.isfinite(v):
                closes[last]=p
    return closes,dict(git_blob_sha1=sig,n_positive_volume=len(closes))

def design(origin,bs,bn):
    end=origin-120
    taps=[end-j*60 for j in range(41)]
    if not all(z in bs and z in bn for z in taps):
        return None
    def changes(src,lag):
        return np.array([1e4*np.log(src[taps[lag]]/src[taps[lag+k]]) for k in HORIZONS])
    a,b=changes(bs,0),changes(bn,0)
    al,bl=changes(bs,10),changes(bn,10)
    return np.stack((np.r_[a,b-a],np.r_[a,al-a],np.r_[a,bl-al]))

def check():
    t=H1
    a={t-j*60:float(100-j) for j in range(43)}
    b={k:v*2 for k,v in a.items()}
    f=design(t,a,b)
    np.testing.assert_array_equal(f[0,3:],0)
    a[t]=1e20;b[t-60]=1e10
    a[t+60]=.001
    np.testing.assert_array_equal(design(t,a,b),f)
    del a[t-42*60]
    assert design(t,a,b) is None

def scores(t,y,prior,p):
    return {k:dict(ba=float(ba(confusion(y,v,prior).sum(0))),
                   brier=float(np.mean((v-y)**2))) for k,v in p.items()}

def run(root,data,manifest_path,minute,out):
    check()
    manifest=json.loads(manifest_path.read_text())
    archive,up=record(root,54)
    t,y,prior,base=(archive[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<time_month("2022-01")
    origin=t-H1
    f=np.full((3,len(t),6),np.nan)
    src={}
    for m in MONTHS:
        qa,bn=minutes(minute,m,False)
        bs,qb=bitstamp(data,manifest,m)
        dates=(origin>=time_month(m))&(origin<time_month(next_month(m)))
        n=0
        for i in np.flatnonzero(dates):
            x=design(origin[i],bs,bn)
            if x is not None:
                f[:,i,:]=x
                n+=1
        src[m]=dict(bitstamp_M1=qb,binance_M1=qa,n_exact=n)
    elig=np.isfinite(f).all(axis=(0,2))
    names=("pair","self_lag","pair_lag")
    pred={k:base.copy() for k in ("cut",*names)}
    live=np.zeros(len(t),dtype=bool)
    folds={}
    for year in range(2017,2022):
        a,b=[time_month(f"{yr}-01") for yr in (year,year+1)]
        train=t<a-20*H1
        test=(t>=a)&(t<b)
        n=int((train&elig).sum())
        if n>=600:
            live|=test&elig
        for name,x in zip(names,f):
            pred[name][test]=overlay(x,base,train,test,elig,y,minimum=600)
        vals={k:v[test] for k,v in pred.items()}
        folds[str(year)]=dict(n_train_eligible=n,n_test_eligible=int((test&elig).sum()),
            n_adjustable=int((test&live).sum()),scores=scores(t[test],y[test],prior[test],vals))
    for k in names:
        np.testing.assert_array_equal(pred[k][~live],base[~live])
    assert live.any()
    preds={k:v[live] for k,v in pred.items()}
    po=scores(t[live],y[live],prior[live],preds)
    conf=np.stack([confusion(y[live],val,prior[live]) for val in preds.values()],axis=1)
    z=origin[live]
    rng=np.random.default_rng(20261206)
    draws=np.zeros((2000,len(preds),4))
    for m in MONTHS:
        ix=(z>=time_month(m))&(z<time_month(next_month(m)))
        days=z//DAY
        unique=np.unique(days[ix])
        if len(unique)==0:
            continue
        block=np.array([conf[ix&(days==d)].sum(0) for d in unique])
        draws+=block[rng.integers(len(block),size=(len(draws),len(block)))].sum(1)
    boot=ba(draws)
    pair={}
    for k in CONTROLS:
        diff=boot[:,tuple(preds).index("pair")]-boot[:,tuple(preds).index(k)]
        point=po["pair"]["ba"]-po[k]["ba"]
        pair[k]=dict(delta=point,ci95=np.quantile(diff,[.025,.975]).tolist(),
                     corrected_lower=float(np.quantile(diff,.05/3)),
                     n_years_won=sum(v["scores"]["pair"]["ba"]>v["scores"][k]["ba"] for v in folds.values()))
    metrics=dict(protocol=PROTOCOL,upstream_content_sha256=up,
        input_manifest_sha256=sha256(manifest_path.read_bytes()).hexdigest(),
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        numpy=np.__version__,sources=src,annual=folds,n_total=len(t),
        n_eligible=int(elig.sum()),n_adjustable=int(live.sum()),
        all_scores=scores(t,y,prior,pred),adjustable_scores=po,adjustable_paired=pair,
        passes=all(v["n_years_won"]>=4 and v["corrected_lower"]>0 for v in pair.values()))
    h=sha256()
    arr=dict(t=t,y=y,prior=prior,adjustable=live,**pred)
    for k,v in arr.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics["predictions_content_sha256"]=h.hexdigest()
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True,allow_nan=False)+"\n")
    np.savez_compressed(out/"private_predictions.npz",**arr)
    print(json.dumps({k:v for k,v in metrics.items() if k not in ("annual","sources")}))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--manifest",type=Path,default=Path("input-manifest.json"))
    p.add_argument("--minutes",type=Path,default=Path("binance_minute_5"))
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.root,a.data,a.manifest,a.minutes,a.out)
