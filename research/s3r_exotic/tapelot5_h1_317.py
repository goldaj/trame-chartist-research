"""H1-317: first occasions of the two remaining monitor months of the frozen tape calendar."""
import argparse,csv,json
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile,BadZipFile
from research.s3r_exotic import printspan_h1_304 as span
from research.s3r_exotic import runprint_h1_306 as burst
from research.s3r_exotic.tapecalendar_h1_310 import date_plan
PROTOCOL="55ec417ce5e40f59b6d832f9ee22bf091fcaf04e"
PINS={
 "2019-11-07":"63572600e87350f1d5679049a44e8338cf7b692d0c67220dc316267a91af108b",
 "2019-12-05":"87267b84d9f0e64ec94799d62de6730825c6a44f154ada5ed8c2dd267df78481",
}

def run(out,fetch):
    span.fixtures()
    burst.check()
    root=Path("printclock_sources");root.mkdir(exist_ok=True)
    known={"2019-04-04","2019-10-10","2019-01-03","2019-02-07","2019-03-07","2019-05-02","2019-06-06","2019-07-04","2019-08-01","2019-09-05"}
    assert tuple(PINS)==tuple(str(d) for d in date_plan() if str(d)[:7] not in {k[:7] for k in known})[:2]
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
