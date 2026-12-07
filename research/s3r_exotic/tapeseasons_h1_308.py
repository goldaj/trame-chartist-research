"""H1-308: two bounded observation dates in April and October."""
import argparse,csv,json
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile,BadZipFile
from research.s3r_exotic import printspan_h1_304 as span
from research.s3r_exotic import runprint_h1_306 as burst
PROTOCOL="68c5da6966ed187a615876f102aaaef67228489a"
PINS={
 "2019-04-04":"d37e1150e8f4556a22cb2ed98d9b6eefe7b5df3be9f06587e273baea2bbf960e",
 "2019-10-10":"d44a2b3e463683c8bfc61c2f15f156665dc3dd3835e69c2ea3b49a518ca14b43",
}

def run(out,fetch):
    span.fixtures()
    burst.check()
    root=Path("printclock_sources");root.mkdir(exist_ok=True)
    total={};stopped=False
    for d,pin in PINS.items():
        if stopped:
            total[d]={"status":"not_requested_after_block"}
            continue
        p=Path("crossvenue02")/f"BTCUSDT-1h-{d[:7]}.zip"
        assert sha256(p.read_bytes()).hexdigest()==pin
        with ZipFile(p) as z, z.open(p.stem+".csv") as stream:
            bars=list(csv.reader(line.decode("ascii") for line in stream))
        r,b=span.acquire(root,d,fetch)
        r["candle_zip_sha256"]=pin
        if b is not None:
            try:
                r["coverage"]=span.process(b,d,bars)
                r["burst"]=burst.analyze(root/f"BTCUSDT-aggTrades-{d}.zip",r["zip_sha256"])
            except (BadZipFile,ValueError,ArithmeticError): r["status"]="unqualified_format"
        total[d]=r
        stopped=r["status"].startswith(("http_3","http_4"))
    obj=dict(protocol=PROTOCOL,days=total,trained=False,
             implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n")
    print(json.dumps(obj,sort_keys=True))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    run(a.out,a.fetch)
