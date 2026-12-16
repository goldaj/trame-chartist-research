#!/usr/bin/env python3
"""Download a fixed, bounded batch of public Binance archives, checking hashes."""
import argparse, concurrent.futures, hashlib, json, os, re, subprocess
from pathlib import Path
DATES=[f"2020-{m:02d}-{d:02d}" for m in (10,11) for d in (8,15,22)] + [f"{y}-{m:02d}-{d:02d}" for y,m in ((2020,12),(2021,5)) for d in (5,8,11,15,19,22)]
ROOT="https://data.binance.vision/data/futures/um/daily/"
def checked(date,kind,root):
    name=f"BTCUSDT-{'metrics' if kind=='metrics' else '1h'}-{date}.zip"
    uri=ROOT+("metrics/BTCUSDT/" if kind=="metrics" else "klines/BTCUSDT/1h/")+name
    z=root/name
    h=root/(name+".CHECKSUM")
    def fetch(uri,out):
        tmp=out.with_suffix(out.suffix+".part")
        p=subprocess.run(["curl","-fLsS","--max-time","18","-o",str(tmp),uri],capture_output=True,timeout=22)
        if p.returncode: raise ValueError(f"{out.name}: curl status {p.returncode}")
        os.replace(tmp,out)
    try:
        if not h.exists(): fetch(uri+".CHECKSUM",h)
        cols=h.read_text(encoding="ascii").strip().split()
        if len(cols)!=2 or cols[1].lstrip("*")!=name or not re.fullmatch(r"[a-fA-F0-9]{64}",cols[0]):
            raise ValueError("invalid checksum format or archive name")
        if not z.exists(): fetch(uri,z)
        actual=hashlib.sha256(z.read_bytes()).hexdigest()
        if actual!=cols[0].lower(): raise ValueError("checksum mismatch; no archive read")
        return date,kind,"ok",actual
    except (ValueError,OSError,subprocess.TimeoutExpired) as exc:
        return date,kind,"excluded",str(exc)
def main():
    a=argparse.ArgumentParser()
    a.add_argument("directory",type=Path)
    a.add_argument("batch",type=int,choices=(0,1,2))
    args=a.parse_args()
    args.directory.mkdir(parents=True,exist_ok=True)
    spec=[(d,k,args.directory) for d in DATES[6*args.batch:6*(args.batch+1)] for k in ("metrics","klines")]
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        rows=list(pool.map(lambda p:checked(*p),spec))
    print(json.dumps(rows,ensure_ascii=False))
if __name__=="__main__": main()
