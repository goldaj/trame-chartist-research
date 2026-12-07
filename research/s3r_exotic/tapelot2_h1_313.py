"""H1-313: second lot of the frozen tape calendar."""
import argparse,csv,json
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile,BadZipFile
from research.s3r_exotic import printspan_h1_304 as span
from research.s3r_exotic import runprint_h1_306 as burst
from research.s3r_exotic.tapecalendar_h1_310 import date_plan
PROTOCOL="50c7e391ad59e60fa6ed242ae253ea9c581ecb51"
PINS={
 "2019-03-07":"2c4a969908c2570299052b4faf27b4a39561b1043babc7a65a846a6a65abaa2e",
 "2019-05-02":"ddffd71adc100760d31ab5ea0fb8d8ccf5f3c80a06a31808a024324b4a693799",
}

def run(out,fetch):
    span.fixtures()
    burst.check()
    root=Path("printclock_sources");root.mkdir(exist_ok=True)
    known={"2019-04-04","2019-10-10","2019-01-03","2019-02-07"}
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
