"""PRINTPROXY: volume and trade-count timing in matched spot minute bars."""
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

PROTOCOL="e6e446d88b341b3f4842e1f2b25b5dbcb3ead64f"
CONTROLS=("cut","uniform","rotated")
from zipfile import ZipFile

def tapes(folder,m):
    qa,px=minutes(folder,m,False)
    p=folder/f"BTCUSDT-1m-{m}.zip"
    out={}
    with ZipFile(p) as z, z.open(p.stem+".csv") as stream:
        for a in csv.reader(line.decode("ascii") for line in stream):
            s=int(a[0])//1000+60
            if s not in px: continue
            v,n=float(a[5]),int(a[8])
            assert s not in out
            if np.isfinite(v) and v>=0 and n>=0: out[s]=(v,n)
    qa["matched_price_and_flow"]=len(out)
    return qa,out

def glyph(a,b,kind):
    if kind=="uniform": b=np.ones_like(b)
    if kind=="rotated": b=np.roll(b,5)
    feat=[]
    for n in (15,60):
        x,y=a[-n:],b[-n:]
        d=x/x.sum()-y/y.sum()
        feat.extend((np.abs(d).sum()/2,(d*d).sum(),d[-n//3:].sum()))
    return np.round(feat,12)

def design(origin,src):
    end=origin-120
    seq=[end-j*60 for j in range(59,-1,-1)]
    if not all(j in src for j in seq): return None
    v,n=np.array([src[j] for j in seq]).T
    if min(v[-15:].sum(),n[-15:].sum(),np.roll(n,5)[-15:].sum(),np.roll(n[-15:],5).sum())<=0:
        return None
    return np.array([glyph(v,n,k) for k in ("proxy","uniform","rotated")])

def check():
    t=3*H1
    cells={t-120-k*60:(1.+k,2+k) for k in range(60)}
    f=design(t,cells)
    assert f.shape==(3,6) and len(np.unique(f,axis=0))==3
    cells[t-60]=(1e20,1)
    cells[t]=(1e19,2)
    np.testing.assert_array_equal(design(t,cells),f)
    np.testing.assert_array_equal(design(t,{k:(2*a,3*b) for k,(a,b) in cells.items()}),f)
    del cells[t-60*42]
    assert design(t,cells) is None

def scores(t,y,prior,p):
    return {k:dict(ba=float(ba(confusion(y,v,prior).sum(0))),
                   brier=float(np.mean((v-y)**2))) for k,v in p.items()}

def run(root,data,manifest_path,minute,out):
    check()
    archive,up=record(root,54)
    t,y,prior,base=(archive[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<time_month("2022-01")
    origin=t-H1
    f=np.full((3,len(t),6),np.nan)
    src={}
    for m in MONTHS:
        qa,bn=tapes(minute,m)
        dates=(origin>=time_month(m))&(origin<time_month(next_month(m)))
        n=0
        for i in np.flatnonzero(dates):
            x=design(origin[i],bn)
            if x is not None:
                f[:,i,:]=x
                n+=1
        src[m]=dict(binance_M1=qa,n_exact=n)
    elig=np.isfinite(f).all(axis=(0,2))
    names=("proxy","uniform","rotated")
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
        diff=boot[:,tuple(preds).index("proxy")]-boot[:,tuple(preds).index(k)]
        point=po["proxy"]["ba"]-po[k]["ba"]
        pair[k]=dict(delta=point,ci95=np.quantile(diff,[.025,.975]).tolist(),
                     corrected_lower=float(np.quantile(diff,.05/3)),
                     n_years_won=sum(v["scores"]["proxy"]["ba"]>v["scores"][k]["ba"] for v in folds.values()))
    metrics=dict(protocol=PROTOCOL,upstream_content_sha256=up,
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        numpy=np.__version__,sources=src,annual=folds,n_total=len(t),
        n_eligible=int(elig.sum()),n_adjustable=int(live.sum()),
        n_changed=int(np.count_nonzero((pred["proxy"]>prior)!=(base>prior))),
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
