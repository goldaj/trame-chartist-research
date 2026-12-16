from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess,hashlib,json,sys,re
M=('2020-09','2020-10','2020-11','2020-12','2021-05','2021-09')
S=(('cm','markPriceKlines','BTCUSD_PERP'),('cm','indexPriceKlines','BTCUSD'),
   ('um','markPriceKlines','BTCUSDT'),('um','indexPriceKlines','BTCUSDT'))
root=Path(sys.argv[1]);root.mkdir(parents=True,exist_ok=True)
cap=(30*1024**2)//24
def curl(args):
    return subprocess.run(['curl','-fLsS','--max-time','14',*args],capture_output=True,timeout=18)
def one(row):
    m,(venue,kind,sym)=row
    name=f"{sym}-1h-{m}.zip"
    uri=f"https://data.binance.vision/data/futures/{venue}/monthly/{kind}/{sym}/1h/{name}"
    prefix=f"{venue}-{kind}-{name}"
    path=root/prefix
    try:
        dh=curl([uri+".CHECKSUM"])
        if dh.returncode:raise ValueError(f"checksum resource curl={dh.returncode}")
        a=dh.stdout.decode("ascii").strip().split()
        if len(a)!=2 or a[1].lstrip("*")!=name or not re.fullmatch(r"[a-fA-F0-9]{64}",a[0]):
            raise ValueError("checksum format or filename")
        if not path.exists():
            z=curl(["--max-filesize",str(cap),"-o",str(path),uri])
            if z.returncode:raise ValueError(f"archive curl={z.returncode}")
        h=hashlib.sha256(path.read_bytes()).hexdigest()
        if h!=a[0].lower():raise ValueError("checksum mismatch: skip")
        (root/(prefix+".CHECKSUM")).write_bytes(dh.stdout)
        return prefix,[uri,path.stat().st_size,"ok",h]
    except (OSError,ValueError,subprocess.TimeoutExpired) as e:
        return prefix,[uri,None,"excluded",str(e)]
with ThreadPoolExecutor(max_workers=5) as pool:
    out=dict(pool.map(one,[(m,s) for m in M for s in S]))
print(json.dumps(out,indent=2))
