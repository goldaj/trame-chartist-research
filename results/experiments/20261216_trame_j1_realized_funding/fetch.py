from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess, hashlib, json, os, re, sys
root=Path(sys.argv[1])
root.mkdir(parents=True,exist_ok=True)
MONTH=["2019-12"]+[f"{y}-{m:02d}" for y in (2020,2021) for m in range(1,13)]
def one(ym):
    a=f"BTCUSDT-fundingRate-{ym}.zip"
    u=f"https://data.binance.vision/data/futures/um/monthly/fundingRate/BTCUSDT/{a}"
    def get(n,url):
        f=root/n
        if not f.exists():
            t=root/(n+".part")
            p=subprocess.run(["curl","-fLsS","--max-time","18","-o",str(t),url],capture_output=True,timeout=22)
            if p.returncode: raise ValueError(f"{n}: HTTP/file failure {p.returncode}")
            os.replace(t,f)
        return f
    try:
        cols=get(a+".CHECKSUM",u+".CHECKSUM").read_text(encoding="ascii").strip().split()
        if len(cols)!=2 or cols[1].lstrip("*")!=a or not re.fullmatch(r"[a-fA-F0-9]{64}",cols[0]):
            raise ValueError("invalid checksum format or archive name")
        actual=hashlib.sha256(get(a,u).read_bytes()).hexdigest()
        if actual!=cols[0].lower():raise ValueError("checksum mismatch; no archive read")
        return ym,"ok",actual
    except (ValueError,OSError,subprocess.TimeoutExpired) as e:
        return ym,"excluded",str(e)
with ThreadPoolExecutor(max_workers=5) as pool:
    r=list(pool.map(one,MONTH))
print(json.dumps(r))
