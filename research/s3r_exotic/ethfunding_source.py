"""Collect 2020–21 ETHUSDT settled funding archives, with native SHA checks."""
import argparse
import csv
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from zipfile import ZipFile
import numpy as np
from research.s3r_exotic.dr8 import H1
from research.s3r_exotic.binance_full import time_month,next_month
ARCHIVE="https://data.binance.vision/data/futures/um/monthly/fundingRate/ETHUSDT/"
MONTHS=[f"{y}-{m:02d}" for y in range(2020,2022) for m in range(1,13)]


def fetch_bytes(url,lim):
    with urlopen(Request(url,headers={"User-Agent":"TRAME-historical-research/1"}),timeout=12) as r:
        assert r.status==200 and r.geturl()==url
        raw=r.read(lim+1)
        assert len(raw)<=lim
        return raw


def month_source(cache,mo,fetch):
    base=f"ETHUSDT-fundingRate-{mo}.zip"
    p=cache/base
    sh=cache/(base+".CHECKSUM")
    gone=cache/(base+".404")
    if gone.exists():
        return dict(status=404,bytes=0,url=ARCHIVE+base),{}
    if fetch and not (p.exists() and sh.exists()):
        try:
            raw=fetch_bytes(ARCHIVE+base,17000)
        except HTTPError as e:
            if e.code!=404:
                raise
            gone.write_text("404")
            return dict(status=404,bytes=0,url=ARCHIVE+base),{}
        tag=fetch_bytes(ARCHIVE+sh.name,1000)
    else:
        raw,tag=p.read_bytes(),sh.read_bytes()
    sig,name=tag.decode("ascii").split()
    assert name.lstrip("*")==base and sha256(raw).hexdigest()==sig
    start,stop=time_month(mo),time_month(next_month(mo))
    vals={};seen=set();invalid=0
    with ZipFile(BytesIO(raw)) as z:
        stem=base.removesuffix(".zip")+".csv"
        assert z.namelist()==[stem] and z.getinfo(stem).file_size<100000
        r=csv.DictReader(z.read(stem).decode("ascii").splitlines())
        assert r.fieldnames==["calc_time","funding_interval_hours","last_funding_rate"]
        for a in r:
            ct=int(a["calc_time"])
            assert ct<time_month("2022-01")*1000
            hour=ct//(H1*1000)
            stamp=hour*H1
            if stamp in seen:
                vals.pop(stamp,None);invalid+=1;continue
            if not (start<=stamp<stop and hour%8==0 and 0<=ct-stamp*1000<=60000 and int(a["funding_interval_hours"])==8):
                invalid+=1;continue
            seen.add(stamp)
            value=float(a["last_funding_rate"])
            assert np.isfinite(value)
            vals[stamp]=value
    if fetch and not p.exists():
        p.write_bytes(raw);sh.write_bytes(tag)
    return dict(status=200,n=len(vals),invalid=invalid,bytes=len(raw)+len(tag),sha256=sig,url=ARCHIVE+base),vals


def run(cache,pins):
    cache.mkdir(parents=True,exist_ok=True)
    with ThreadPoolExecutor(max_workers=6) as pool:
        parts=list(pool.map(lambda m:month_source(cache,m,True),MONTHS))
    info={m:x[0] for m,x in zip(MONTHS,parts)}
    sizes=sum(v["bytes"] for v in info.values())
    assert sizes<500000
    doc=dict(months=info,bytes=sizes,base_url=ARCHIVE,n=sum(len(v) for _,v in parts))
    pins.write_text(json.dumps(doc,indent=2,sort_keys=True)+"\n")
    print(doc["n"],doc["bytes"],sha256(pins.read_bytes()).hexdigest())


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--cache",type=Path,required=True)
    p.add_argument("--pins",type=Path,required=True)
    a=p.parse_args()
    run(a.cache,a.pins)
