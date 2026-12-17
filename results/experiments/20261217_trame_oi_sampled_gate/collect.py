"""Collect only the frozen 2020/21 calendar sampling frame; no trades or credentials."""
from datetime import date
import hashlib
import pathlib
import sys
import time
import urllib.error
import urllib.request
out=pathlib.Path(sys.argv[1])
out.mkdir(parents=True,exist_ok=True)
root="https://data.binance.vision/data/futures/um/daily/metrics/BTCUSDT/"
dates=[date(y,m,d) for y in (2020,2021) for m in range(1,13)
       if (y,m)>=(2020,9) for d in range(1,8)]
assert len(dates)==112 and dates[-1]<date(2022,1,1)
def get(url):
    with urllib.request.urlopen(url,timeout=10) as r:
        return r.read()
for day in dates:
    fn=f"BTCUSDT-metrics-{day}.zip"
    target=out/fn
    sums=out/(fn+".CHECKSUM")
    if target.exists() and sums.exists():
        digest=sums.read_text().split()[0].lower()
        if hashlib.sha256(target.read_bytes()).hexdigest()==digest:
            print(day,"cached",flush=True)
            continue
    try:
        body=get(root+fn)
        mark=get(root+fn+".CHECKSUM")
    except urllib.error.HTTPError as ex:
        if ex.code==404:
            print(day,"missing",flush=True)
            continue
        raise
    if hashlib.sha256(body).hexdigest()!=mark.decode().split()[0].lower():
        raise ValueError(f"{day}: checksum mismatch")
    target.write_bytes(body)
    sums.write_bytes(mark)
    print(day,"verified",flush=True)
    time.sleep(.6)
