"""Read local ALFRED edition pairs, disallow observations after publication."""
from csv import DictReader
from datetime import date, datetime, time, timedelta, timezone
from decimal import Decimal
from hashlib import sha256
import io
import json
from pathlib import Path
import sys
from zoneinfo import ZoneInfo
RELEASES=("2021-06-28","2021-07-26","2021-08-30")
SERIES=("PRODSAMFRBDAL","FPRODSAMFRBDAL")
def gate(value):
    cutoff=datetime.combine(value+timedelta(days=2),time(0),ZoneInfo("America/Chicago")).astimezone(timezone.utc)
    return cutoff.date()+timedelta(days=int(cutoff.time()!=time(0)))
def run(p):
    prior={};out=[]
    for d in RELEASES:
        ref=d[:7]+"-01";obs={};pins={}
        for s in SERIES:
            z=(p/f"{d}-{s}.csv").read_bytes()
            k=s+"_"+d.replace("-","")
            rows={r["observation_date"]:Decimal(r[k]) for r in DictReader(io.StringIO(z.decode())) if r[k] not in ("",".")}
            assert max(rows)==ref and ref in rows
            obs[s]=rows;pins[s]=sha256(z).hexdigest()
        common=sum(len(prior[s].keys() & obs[s].keys()) for s in prior)
        changes=sum(sum(obs[s][k]!=prior[s][k] for k in prior[s].keys() & obs[s].keys()) for s in prior)
        now=obs[SERIES[0]][ref];future=obs[SERIES[1]][ref]
        out.append(dict(date=d,gate=str(gate(date.fromisoformat(d))),gap=float(future-now),
                        comparison_cells=common,revised_cells=changes,source_sha256=pins))
        prior=obs
    return out
if __name__=="__main__":
    assert str(gate(date(2021,6,28)))=="2021-07-01"
    print(json.dumps(run(Path(sys.argv[1])),indent=2))
