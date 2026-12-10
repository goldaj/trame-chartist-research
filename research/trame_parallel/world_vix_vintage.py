"""Audit dated archival VIX retrieval without publishing price levels."""
import csv,sys,json
from hashlib import sha256
from pathlib import Path
DATES=("2020-03-19","2020-03-20","2020-03-23")
SERIES=("VIXCLS","VXVCLS")
def run(root):
    diag={}
    for k in SERIES:
        diag[k]={}
        for v in DATES:
            p=root/f"{k}_{v}.csv"
            if not p.exists():diag[k][v]=None;continue
            rr=csv.DictReader(p.read_text().splitlines())
            field=f"{k}_{v.replace('-','')}"
            assert rr.fieldnames==["observation_date",field]
            ds=[]
            for row in rr:
                day=row["observation_date"]
                assert "2020-03-16"<=day<="2020-03-23"
                if row[field] not in ("","."):
                    assert day<=v
                    ds.append(day)
            assert ds and len(ds)==len(set(ds))
            diag[k][v]=dict(available_days=len(ds),last_observation=max(ds),pin=sha256(p.read_bytes()).hexdigest())
    print(json.dumps(diag,sort_keys=True,indent=2))
if __name__=="__main__":run(Path(sys.argv[1]))
