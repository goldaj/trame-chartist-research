"""H1-344: bounded July and August dates in the frozen tape calendar."""
import argparse,csv,json
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile,BadZipFile
from research.s3r_exotic import printspan_h1_304 as span
from research.s3r_exotic import runprint_h1_306 as burst
from research.s3r_exotic.tapecalendar_h1_310 import date_plan
PROTOCOL="79ed3d50bccb35813b2514fa4ae922b4bf80504c"
PINS={"2019-07-18":"f45beec30a4812d42b8eb3a34da3f75e5dee0433032a06ba57ff48644ee7c2f9","2019-08-15":"50b058b5774190b577f1bc45767aeb33f4e947dc00e8d143f6c4afa0f5a3cd34"}

def run(out,fetch):
    span.fixtures()
    burst.check()
    root=Path("printclock_sources");root.mkdir(exist_ok=True)
    known={"2019-04-04","2019-10-10","2019-01-03","2019-02-07","2019-03-07","2019-05-02","2019-06-06","2019-07-04","2019-08-01","2019-09-05","2019-11-07","2019-12-05","2019-10-03","2019-01-10","2019-02-14","2019-03-14","2019-04-11","2019-05-09","2019-06-13","2019-07-11","2019-08-08","2019-09-12","2019-11-14","2019-12-12","2019-01-17","2019-02-21","2019-03-21","2019-04-18","2019-05-16","2019-06-20"}
    assert tuple(PINS)==tuple(str(d) for d in date_plan() if str(d) not in known)[:2]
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
