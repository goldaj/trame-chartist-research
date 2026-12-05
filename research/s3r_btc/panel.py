"""Build bounded pre-2022 panels, without accessing any reserved labels."""
import csv
from array import array
from datetime import datetime
import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path
import numpy as np

START_MONITOR=int(datetime.fromisoformat("2020-01-01T00:00:00+00:00").timestamp())
END_MONITOR=int(datetime.fromisoformat("2022-01-01T00:00:00+00:00").timestamp())
SECONDS={"D1":86400,"H1":3600,"M1":60}


def files(folder,interval):
    if interval=="D1":return [folder/"daily_prefix.csv"]
    if interval=="H1":return [folder/"BTCUSD_bitstamp_hourly_2012-2026.csv.gz"]
    return [folder/f"BTCUSD_bitstamp_1min_{year}.csv.gz" for year in range(2012,2022)]


def read(interval, folder):
    stamp=array("q")
    close,volume=(array("d") for _ in range(2))
    stop=False
    for p in files(folder,interval):
        if stop:break
        open_f=gzip.open if p.suffix==".gz" else open
        with open_f(p,"rt",encoding="utf-8",newline="") as stream:
            rdr=csv.reader(stream)
            assert next(rdr)[:6]==["datetime_utc","open","high","low","close","volume"]
            for row in rdr:
                if row[0][:4]>="2022":
                    stop=True
                    break  # do not convert reserved prices or calculate returns
                t=int(datetime.fromisoformat(row[0]).timestamp())
                cl,v=float(row[4]),float(row[5])
                if not(np.isfinite(cl) and np.isfinite(v) and cl>0 and v>=0):
                    raise ValueError(f"invalid close or volume at {row[0]}")
                if not row[0].endswith("+00:00") or t%SECONDS[interval] or stamp and stamp[-1]>=t:
                    raise ValueError(f"invalid UTC time grid at {row[0]}")
                stamp.append(t);close.append(cl);volume.append(v)
    return tuple(np.asarray(z) for z in (stamp,close,volume))


def panel(interval, folder):
    ts,c,v=read(interval,folder)
    step=SECONDS[interval]
    valid=np.r_[False,(np.diff(ts)==step)&(v[:-1]>0)&(v[1:]>0)]
    i=np.arange(len(c))
    since=i-np.maximum.accumulate(np.where(valid,0,i))
    stride=60 if interval=="M1" else 1
    labels=ts+step
    eligible=(since>=21)&((since-1)%stride==0)&(labels<END_MONITOR)
    spots=[i[eligible&(labels<START_MONITOR)],i[eligible&(labels>=START_MONITOR)]]
    rng=np.random.default_rng(20261025)
    counts=[len(z) for z in spots]
    paths=files(folder,interval)
    out={"raw_rows":len(c),"eligible_train":counts[0],"eligible_monitor":counts[1],
        "zero_volume_rows":int((v==0).sum()),"stride":stride,
        "source_sha256":{p.name:sha256(p.read_bytes()).hexdigest() for p in paths},
        "max_parsed_open":int(ts[-1])}
    ret=np.r_[0.,10000*np.log(c[1:]/c[:-1])]
    for k,j,cap in zip(("train","monitor"),spots,(4096,1024)):
        ix=np.sort(rng.choice(j,cap,replace=False)) if len(j)>cap else j
        assert np.all(since[ix]>=21)
        out.update({f"{k}_x":ret[ix[:,None]+np.arange(-20,0)],
                    f"{k}_y":ret[ix],f"{k}_anchor":c[ix-1],f"{k}_target":c[ix],
                    f"{k}_label_ts":labels[ix],f"{k}_origin_ts":ts[ix]})
    return out


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("interval",choices=SECONDS)
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    opt=p.parse_args()
    d=panel(opt.interval,opt.data)
    np.savez_compressed(opt.out,**{k:v for k,v in d.items() if not isinstance(v,dict)},
        source_sha256=np.array(json.dumps(d["source_sha256"])))
    print(opt.interval,{k:v for k,v in d.items() if k.startswith("eligible") or k in ("raw_rows","stride","zero_volume_rows")},len(d["train_y"]),len(d["monitor_y"]),flush=True)
