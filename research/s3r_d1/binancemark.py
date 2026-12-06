"""BINANCEMARK-D1: sensitivity of native daily labels to both endpoints."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.binance_full import MONTHS,load_month
from research.s3r_exotic.dr8 import H1,month,confusion,ba
from research.s3r_d1.anchormark_d1 import record

PROTOCOL="e036b5ed6fc7bdc482f1068de305820d2971fd3c"
DAY=24*H1


def daily_close(hour):
    return {t:c for t,c in hour.items() if t%DAY==0 and all(t-j*H1 in hour for j in range(24))}


def label_marks(t,hour):
    real=np.array([hour[q] for q in t])
    median=np.median([[hour[q-j*H1] for j in range(3)] for q in t],axis=1)
    return real,median


def check():
    h={t*H1:float(t) for t in range(1,73)}
    assert list(daily_close(h))==[DAY,2*DAY,3*DAY]
    x,y=label_marks(np.array([DAY,3*DAY]),h)
    np.testing.assert_array_equal(x,[24.,72.])
    np.testing.assert_array_equal(y,[23.,71.])
    h.pop(39*H1)
    assert list(daily_close(h))==[DAY,3*DAY]


def run(root,folder,out):
    check()
    prices={}
    hashes={}
    for m in MONTHS:
        meta,close=load_month(folder,m,False)
        assert not prices.keys() & close.keys()
        prices.update(close)
        hashes[m]=meta["sha256"]
    daily=daily_close(prices)
    a,ha=record(root,38)
    b,hb=record(root,39)
    for k in ("t","y","prior","additive"):
        np.testing.assert_array_equal(a[k],b[k])
    t,y,prior=(a[k] for k in ("t","y","prior"))
    assert len(t)==1826 and t.max()<int(np.datetime64("2022","s").astype(int))
    ok=np.array([i in daily and i-DAY in daily for i in t])
    h0,m0=label_marks(t[ok]-DAY,prices)
    h1,m1=label_marks(t[ok],prices)
    assert ok.sum()==1533
    pp=(a["additive"][ok],b["hours3"][ok])
    names=("bitstamp","binance_CC","binance_MC","binance_CM","binance_MM")
    labels=(y[ok],h1>h0,h1>m0,m1>h0,m1>m0)
    cm=np.stack([[confusion(yy,p,prior[ok]) for p in pp] for yy in labels])
    g=month(t[ok]); ms=np.unique(g)
    blocks=np.stack([cm[:,:,g==j].sum(2) for j in ms])
    draws=np.random.default_rng(20261206).integers(len(ms),size=(2000,len(ms)))
    absba=ba(cm.sum(2))
    bb=ba(blocks[draws].sum(1))
    gaps=absba[:,0]-absba[:,1]
    bp=bb[:,:,0]-bb[:,:,1]
    effects={}
    for i in (2,3):
        effects[names[i]]=dict(delta=float(gaps[i]-gaps[1]),
                    adjusted=np.quantile(bp[:,i]-bp[:,1],[.0125,.9875]).tolist())
    valid_inside=((t>=min(daily)+DAY)&(t<=max(daily))).sum()
    payload=dict(n_original=len(t),in_period=int(valid_inside),matched=int(ok.sum()),n_months=len(ms),
        n_daily_complete=len(daily),agreement_with_native_binance=[float((yy==labels[1]).mean()) for yy in labels],
        row=list(names),columns=["twin","censored"],
        ba=absba.tolist(),brier=[[float(np.mean((p-yy)**2)) for p in pp] for yy in labels],
        paired_gap=gaps.tolist(),gap_ci95=np.quantile(bp,[.025,.975],axis=0).T.tolist(),
        effects=effects,
        hashes=hashes,numpy=np.__version__,protocol=PROTOCOL,upstream_content_sha256=[ha,hb],
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(payload,indent=2,sort_keys=True,allow_nan=False)+"\n")
    print(json.dumps({k:v for k,v in payload.items() if k!="hashes"}))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.root,a.private,a.out)
