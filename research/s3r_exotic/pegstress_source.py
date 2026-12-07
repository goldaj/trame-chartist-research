"""Bounded Binance USDC/USDT H1 archives for PEGSTRESS."""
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

URL="https://data.binance.vision/data/spot/monthly/klines/USDCUSDT/1h/"
MONTHS=[f"{y}-{m:02}" for y in range(2020,2022) for m in range(1,13)]


def name(ym):
    return "USDCUSDT-1h-"+ym+".zip"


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
        data=r.read(200_001)
        assert len(data)<=200_000
        return data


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
                if not np.isfinite(close) or not .1<close<10.:
                    invalid+=1
                    continue
                if int(row[8])<=0:
                    discarded+=1
                    continue
                values[end]=close
    assert values
    if fetch:
        if not check.exists():
            check.write_bytes(sum_raw)
        if not dest.exists():
            dest.write_bytes(zip_raw)
    return dict(month=ym,sha256=sig,n=len(values),incomplete_discarded=discarded,invalid_discarded=invalid,duplicate_hours=duplicate,clock_rows=(hi-lo)//H1),values


def run(cache,pins):
    cache.mkdir(parents=True,exist_ok=True)
    with ThreadPoolExecutor(max_workers=6) as pool:
        parts=list(pool.map(lambda ym:load_month(cache,ym,True),MONTHS))
    info=[x[0] for x in parts]
    doc=dict(base_url=URL,n=len(info),months=info,total_valid=sum(x["n"] for x in info))
    pins.write_text(json.dumps(doc,indent=2,sort_keys=True)+"\n")
    print(doc["n"],doc["total_valid"],sha256(pins.read_bytes()).hexdigest())
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--cache",type=Path,required=True)
    p.add_argument("--pins",type=Path,required=True)
    a=p.parse_args()
    run(a.cache,a.pins)
