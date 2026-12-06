"""Audit two frozen D1 forecasts against matched Binance and Bitstamp labels."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.binance_full import MONTHS,load_month
from research.s3r_exotic.dr8 import H1,month,confusion,ba
from research.s3r_d1.anchormark_d1 import record

PROTOCOL="ddc3f949bcb58e83af992c3523f186dfa435aeaf"
DAY=24*H1


def daily_close(hour):
    return {t:c for t,c in hour.items() if t%DAY==0 and all(t-j*H1 in hour for j in range(24))}


def check():
    h={t*H1:float(t) for t in range(1,73)}
    assert list(daily_close(h))==[DAY,2*DAY,3*DAY]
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
    y_b=np.array([daily[i]>daily[i-DAY] for i in t[ok]],dtype=bool)
    pp=(a["additive"][ok],b["hours3"][ok])
    labels=(y[ok],y_b)
    cm=np.stack([[confusion(yy,p,prior[ok]) for p in pp] for yy in labels])
    g=month(t[ok]); ms=np.unique(g)
    blocks=np.stack([cm[:,:,g==j].sum(2) for j in ms])
    draws=np.random.default_rng(20261206).integers(len(ms),size=(2000,len(ms)))
    absba=ba(cm.sum(2))
    bb=ba(blocks[draws].sum(1))
    gaps=absba[:,0]-absba[:,1]
    bp=bb[:,:,0]-bb[:,:,1]
    da=bp[:,1]-bp[:,0]
    valid_inside=((t>=min(daily)+DAY)&(t<=max(daily))).sum()
    payload=dict(n_original=len(t),in_period=int(valid_inside),matched=int(ok.sum()),n_months=len(ms),
        n_daily_complete=len(daily),agreement=float((labels[0]==labels[1]).mean()),
        row=["bitstamp","binance_spot_btcusdt"],columns=["twin","censored"],
        ba=absba.tolist(),brier=[[float(np.mean((p-yy)**2)) for p in pp] for yy in labels],
        paired_gap=gaps.tolist(),gap_ci95=np.quantile(bp,[.025,.975],axis=0).T.tolist(),
        delta=float(gaps[1]-gaps[0]),delta_ci95=np.quantile(da,[.025,.975]).tolist(),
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
