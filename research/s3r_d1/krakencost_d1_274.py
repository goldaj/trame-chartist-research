"""Conservative source budgeting without requests, targets or fitting."""
import argparse,json
from hashlib import sha256
from pathlib import Path
PROTOCOL="001c3e8307452d589c06c41d89812e6a9fa681b0"
CAP=512*1024

def calculate(x):
    assert x["covered"] and x["trained"] is False
    assert len(x["n_per_hour"])==6 and min(x["n_per_hour"])>0
    n=len(x["pages"])
    cost=sum(p["bytes"] for p in x["pages"])
    out={}
    for m in sorted(set((1,n,5))):
        out[str(m)]={"requests":120*m,"mean_size_mib":120*m*(cost/n)/2**20,"worst_size_mib":120*m*CAP/2**20}
    return dict(observed_n_pages=n,observed_block_bytes=cost,origins_needed={"train":90,"monitor":30},
                thursdays_2019=52,thursdays_shortfall=68,scenarios=out,trained=False)

def run(out):
    x=Path("daily273/metrics.json").read_bytes()
    r=calculate(json.loads(x))
    assert r["scenarios"]["5"]["worst_size_mib"]==300
    r.update(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
             source_metrics_sha256=sha256(x).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,indent=2,sort_keys=True)+"\n")
    print(json.dumps(r,sort_keys=True))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.out)
