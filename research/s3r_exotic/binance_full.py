"""Reproducible pre-2022 Spot Binance BTCUSDT H1 venue audit."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from datetime import datetime,timezone
from hashlib import sha256
from io import BytesIO,TextIOWrapper
import json
from pathlib import Path
from urllib.request import Request,urlopen
import zipfile
import numpy as np
from research.s3r_exotic.dr8 import H1,month,confusion,ba
from research.s3r_exotic.reckon import record

PROTOCOL="6823456b25b9bf7cd49c4f5bfd24ffd9b9f144b8"
URL="https://data.binance.vision/data/spot/monthly/klines/BTCUSDT/1h/"
PIN="cc36c481c31ef93115d96b5a7045ec2ef737e5339546d6688cb1f677526c6787"
MONTHS=[f"{y}-{m:02}" for y in range(2017,2022) for m in range(1,13) if y>2017 or m>=8]


def name(ym):
    return "BTCUSDT-1h-"+ym+".zip"


def time_month(ym):
    y,m=map(int,ym.split("-"))
    return int(datetime(y,m,1,tzinfo=timezone.utc).timestamp())


def next_month(ym):
    y,m=map(int,ym.split("-"))
    return f"{y+int(m==12)}-{1+m%12:02}"


def get(path):
    req=Request(URL+path,headers={"User-Agent":"TRAME-historical-research/1"})
    with urlopen(req,timeout=18) as r:
        assert r.status==200 and r.geturl()==URL+path
        return r.read(2_000_000)


def load_month(folder,ym,fetch):
    base=name(ym)
    dest=folder/base
    check=folder/(base+".CHECKSUM")
    if fetch and not (dest.exists() and check.exists()):
        sum_raw=get(base+".CHECKSUM")
        zip_raw=get(base)
    else:
        sum_raw=check.read_bytes()
        zip_raw=dest.read_bytes()
    sig,filename=sum_raw.decode("ascii").strip().split()
    if filename.lstrip("*")!=base or sig!=sha256(zip_raw).hexdigest():
        raise ValueError(f"{ym}: provider checksum mismatch")
    if ym=="2020-03" and sig!=PIN:
        raise ValueError("March 2020 differs from the previously frozen GitHub pin")
    values={}
    discarded=0
    invalid=0
    duplicate=0
    seen=set()
    lo,hi=time_month(ym),time_month(next_month(ym))
    with zipfile.ZipFile(BytesIO(zip_raw)) as z:
        member=base.removesuffix(".zip")+".csv"
        assert z.namelist()==[member] and z.getinfo(member).file_size<1_000_000
        with z.open(member) as csv_bytes:
            for row in csv.reader(TextIOWrapper(csv_bytes,encoding="ascii")):
                assert len(row)==12
                s,e=int(row[0]),int(row[6])
                end=s//1000+H1
                if s%(H1*1000)!=0 or not lo<=s//1000<hi or not s<=e<=s+H1*1000-1:
                    invalid+=1
                    continue
                if s in seen:
                    values.pop(end,None)
                    duplicate+=1
                    continue
                seen.add(s)
                if e!=s+H1*1000-1:
                    discarded+=1
                    continue
                close=float(row[4])
                if not np.isfinite(close) or close<=0.:
                    invalid+=1
                    continue
                values[end]=close
    assert values
    if fetch:
        if not check.exists():
            check.write_bytes(sum_raw)
        if not dest.exists():
            dest.write_bytes(zip_raw)
    return dict(month=ym,sha256=sig,n=len(values),incomplete_discarded=discarded,invalid_discarded=invalid,duplicate_hours=duplicate,clock_rows=(hi-lo)//H1),values


def joined(t,markets):
    prev=t-H1
    match=np.array([(int(a) in markets and int(b) in markets) for a,b in zip(t,prev)],dtype=bool)
    truth=np.array([markets[a]>markets[b] for a,b in zip(t[match],prev[match])],dtype=bool)
    return match,truth


def check():
    assert len(MONTHS)==53 and MONTHS[-1]=="2021-12"
    assert time_month(next_month(MONTHS[-1]))==1640995200
    m,y=joined(np.arange(6)*H1,{0:2.,H1:3.,3*H1:1.,4*H1:1.})
    np.testing.assert_array_equal(m,[False,True,False,False,True,False])
    np.testing.assert_array_equal(y,[True,False])


def run(root,folder,out,fetch):
    check()
    folder.mkdir(mode=0o700,parents=True,exist_ok=True)
    bymonth=[]
    all_prices={}
    # The GitHub-archived checksum is independently verified first.
    first=load_month(folder,"2020-03",fetch)
    rest=[m for m in MONTHS if m!="2020-03"]
    with ThreadPoolExecutor(max_workers=3 if fetch else 1) as pool:
        batches=[first,*pool.map(lambda ym:load_month(folder,ym,fetch),rest)]
    for meta,prices in sorted(batches,key=lambda z:z[0]["month"]):
        assert not all_prices.keys() & prices.keys()
        all_prices.update(prices)
        bymonth.append(meta)
    a,ha=record(root,54)
    b,hb=record(root,115)
    for k in ("t","y","prior","cut"):
        np.testing.assert_array_equal(a[k],b[k])
    t,y,pri=a["t"],a["y"],a["prior"]
    assert t.max()<time_month("2022-01") and len(t)==43800
    mask,y_bn=joined(t,all_prices)
    y_bs=y[mask]
    dt=t[mask]
    native=(y_bs,y_bn)
    preds=(a["cut"][mask],b["min5"][mask])
    groups=month(dt); gm=np.unique(groups)
    cm=np.stack([[confusion(yy,p,pri[mask]) for p in preds] for yy in native])
    blocks=np.stack([cm[:,:,groups==k].sum(2) for k in gm])
    draws=np.random.default_rng(20261206).integers(len(gm),size=(2000,len(gm)))
    score=ba(cm.sum(2))
    bx=ba(blocks[draws].sum(1))
    gaps=score[:,0]-score[:,1]
    bp=bx[:,:,0]-bx[:,:,1]
    delta=bp[:,1]-bp[:,0]
    agree=(y_bs==y_bn)
    brier=[[float(np.mean((p-yy)**2)) for p in preds] for yy in native]
    out.mkdir(mode=0o700,parents=True,exist_ok=True)
    coverage=((t>=min(all_prices)+H1)&(t<=max(all_prices))).sum()
    payload=dict(protocol=PROTOCOL,upstream_content_sha256=[ha,hb],numpy=np.__version__,months=bymonth,
        windows=len(gm),candles=len(all_prices),overlap=int(mask.sum()),eligible_in_period=int(coverage),
        label_agreement=float(agree.mean()),rows=["bitstamp","binance_spot_btcusdt"],columns=["cut","censored"],
        ba=score.tolist(),paired_gap=gaps.tolist(),gap_ci95=np.quantile(bp,[.025,.975],axis=0).T.tolist(),
        delta=float(gaps[1]-gaps[0]),delta_ci95=np.quantile(delta,[.025,.975]).tolist(),brier=brier,
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    (out/"metrics.json").write_text(json.dumps(payload,indent=2,sort_keys=True,allow_nan=False)+"\n")
    print(json.dumps({k:v for k,v in payload.items() if k not in ("months","upstream_content_sha256")}))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    cli=p.parse_args()
    run(cli.root,cli.private,cli.out,cli.fetch)
