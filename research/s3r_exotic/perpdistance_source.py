"""Bounded collector and validator of hourly USD-M mark/index bars before 2022."""
import argparse,csv,hashlib,io,json,re
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,UTC
from pathlib import Path
from urllib.request import Request,urlopen
import zipfile

BASE="https://data.binance.vision/data/futures/um/monthly"
KINDS=("markPriceKlines","indexPriceKlines")
MONTHS=[f"2021-{m:02d}" for m in range(1,13)]
H1=3600

def pull(url,cap):
    with urlopen(Request(url,headers={"User-Agent":"TRAME-historical-research/1"}),timeout=10) as f:
        assert f.status==200 and f.geturl()==url
        raw=f.read(cap+1)
        assert 0<len(raw)<=cap
        return raw

def parse(raw,month,base):
    start=int(datetime.fromisoformat(month+"-01").replace(tzinfo=UTC).timestamp())
    if month.endswith("12"):
        stop=int(datetime.fromisoformat("2022-01-01").replace(tzinfo=UTC).timestamp())
    else:
        stop=int(datetime.fromisoformat(f"{month[:5]}{int(month[-2:])+1:02d}-01").replace(tzinfo=UTC).timestamp())
    tape={}
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        files=z.infolist()
        assert len(files)==1 and files[0].filename==base.removesuffix(".zip")+".csv" and files[0].file_size<=500_000
        data=csv.reader(z.read(files[0]).decode("ascii").splitlines())
        for row in data:
            if row[0] in ("open_time","openTime"):
                continue
            assert len(row)==12
            a,b=int(row[0]),int(row[6])
            assert a%(H1*1000)==0 and b==a+H1*1000-1 and start<=a//1000<stop
            close=float(row[4]); lo,hi=float(row[3]),float(row[2])
            t=a//1000+H1
            assert 0.<lo<=close<=hi<1e8 and t not in tape
            tape[t]=close
    assert tape and list(tape)==sorted(tape)
    return tape

def collect(folder,kind,month,fetch):
    assert kind in KINDS and month in MONTHS
    base=f"BTCUSDT-1h-{month}.zip"; key=f"{kind}-{month}"
    url=f"{BASE}/{kind}/BTCUSDT/1h/{base}"
    p=folder/(key+".zip"); side=folder/(key+".zip.CHECKSUM")
    raw=p.read_bytes() if p.exists() else pull(url,100_000) if fetch else None
    check=side.read_bytes() if side.exists() else pull(url+".CHECKSUM",4096) if fetch else None
    assert raw and check and len(raw)<=100_000 and len(check)<=4096
    hexhash,name=check.decode("ascii").split()
    assert re.fullmatch(r"[a-f0-9]{64}",hexhash) and name.lstrip("*")==base and hashlib.sha256(raw).hexdigest()==hexhash
    tape=parse(raw,month,base)
    if fetch:
        p.write_bytes(raw);side.write_bytes(check)
    return dict(key=key,url=url,sha256=hexhash,bytes=len(raw),rows=len(tape)),tape

def qualify(folder,fetch):
    folder.mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=6) as pool:
        a=list(pool.map(lambda q:collect(folder,*q,fetch)[0],[(kind,m) for kind in KINDS for m in MONTHS]))
    out=(json.dumps(a,indent=2,sort_keys=True)+"\n").encode()
    (folder/"perpdistance-pins-2021.json").write_bytes(out)
    print(len(a),sum(v["bytes"] for v in a),hashlib.sha256(out).hexdigest())

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    args=p.parse_args()
    qualify(args.private,args.fetch)
