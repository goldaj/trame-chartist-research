from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess,hashlib,json,sys,re
D=["2020-03-08","2020-04-08","2020-04-15","2020-04-22","2020-09-15","2020-09-22","2021-09-15","2021-09-22"]
ROOT="https://data.binance.vision/data/spot/daily/aggTrades/BTCUSDT/"
LIMIT=20*1024**2
BUDGET=100*1024**2
root=Path(sys.argv[1]);root.mkdir(parents=True,exist_ok=True)
def curl(args):
    return subprocess.run(['curl','-LsS','--max-time','20',*args],capture_output=True,timeout=23)
def name(day):return f'BTCUSDT-aggTrades-{day}.zip'
def head(day):
    A=name(day)
    q=curl(['-I','-w','\nHTTP=%{http_code}\n',ROOT+A])
    out=q.stdout.decode(errors="replace").lower()
    sz=re.findall(r"^content-length:\s*(\d+)",out,re.M)
    code=re.findall(r"http=(\d+)",out)
    return day,(int(code[-1]) if code else None),int(sz[-1]) if sz else None
with ThreadPoolExecutor(max_workers=4) as e:
    H=list(e.map(head,D))
for day,code,n in H: print(f"{day} {code} {n}",file=sys.stderr)
queue=[]; results={}; budget=BUDGET
for day,code,n in H:
    if code!=200 or n is None or n>LIMIT or n>budget:
        results[day]=[code,n,"excluded",("above limit" if n and n>LIMIT else "missing size/status or overall cap")]
    else:
        queue.append((day,code,n));budget-=n
def acquire(src):
    day,status,n=src
    A=name(day); path=root/A
    try:
        h=curl(['-f',ROOT+A+'.CHECKSUM'])
        if h.returncode:raise ValueError("unavailable checksum")
        parts=h.stdout.decode("ascii").strip().split()
        if len(parts)!=2 or parts[1].lstrip("*")!=A or not re.fullmatch(r"[a-fA-F0-9]{64}",parts[0]):
            raise ValueError("checksum format or name")
        if not path.exists():
            z=curl(['-f','--max-filesize',str(n),'-o',str(path),ROOT+A])
            if z.returncode:raise ValueError("download failure")
        if path.stat().st_size!=n:raise ValueError("declared size mismatch")
        sha=hashlib.sha256(path.read_bytes()).hexdigest()
        if sha!=parts[0].lower():raise ValueError("checksum mismatch; no archive read")
        (root/(A+".CHECKSUM")).write_bytes(h.stdout)
        return day,[status,n,"ok",sha]
    except (ValueError,OSError,subprocess.TimeoutExpired) as e:
        return day,[status,n,"excluded",str(e)]
with ThreadPoolExecutor(max_workers=3) as e:
    results.update(e.map(acquire,queue))
print(json.dumps(results,indent=2))
