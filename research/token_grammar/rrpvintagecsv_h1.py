"""Audit dated ALFRED series columns against original NY Fed archives."""
import argparse
import csv
from datetime import date,timedelta
from decimal import Decimal,InvalidOperation
from hashlib import sha256
import io
import json
from pathlib import Path
DATES={"2021-04-01":418,"2021-09-03":423,"2021-09-10":423,"2021-12-31":425}
PROTOCOL="b3d6f57f000c95293ff394301dd92a4e28056401"

def compare(folder,archives):
    out={}
    for d,cycle in DATES.items():
        day=date.fromisoformat(d)
        raw=(archives/f"exotic{cycle}"/"private"/"body").read_bytes()
        rows=json.loads(raw)["repo"]["operations"]
        c=[r for r in rows if r["operationDate"]==d and r["operationType"]=="Reverse Repo" and r["term"]=="Overnight" and not r["note"]]
        assert len(c)==1
        amount=Decimal(c[0]["totalAmtAccepted"])
        for v in (day,day-timedelta(days=1)):
            lo=day-timedelta(days=3)
            url=("https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=RRPONTSYD"
                 f"&cosd={lo}&coed={d}&vintage_date={v}&revision_date={v}")
            f=folder/f"{d}_{v}.csv"
            b=f.read_bytes() if f.exists() else b""
            if len(b)>32768: raise ValueError("CSV cap")
            status="missing_download"
            row_count=0; headers=[]; latest=None
            if b:
                view=csv.DictReader(io.StringIO(b.decode("utf-8-sig",errors="replace")))
                headers=view.fieldnames or []
                col="RRPONTSYD_"+v.strftime("%Y%m%d")
                if len(headers)==2 and headers[0].lower() in ("observation_date","date") and headers[1]==col:
                    data=[]
                    try:
                        for line in view:
                            obs=date.fromisoformat(line[headers[0]])
                            data.append((obs,line[col]))
                        row_count=len(data)
                        latest=max((obs.isoformat() for obs,_ in data),default=None)
                        if len({x[0] for x in data})!=row_count or any(not lo<=obs<=v for obs,_ in data):
                            status="out_of_vintage_or_duplicate"
                        else:
                            r=[n for obs,n in data if obs==day and n not in ("",".",None)]
                            status="observation_absent" if not r else "equal" if Decimal(r[0])*10**9==amount else "different"
                    except (ValueError,TypeError,InvalidOperation):
                        status="invalid_value"
                else:
                    status="wrong_or_missing_header"
            out[f"{d}@{v}"]=dict(source=url,source_bytes=len(b),source_sha256=sha256(b).hexdigest(),
                ny_fed_archive_sha256=sha256(raw).hexdigest(),status=status,
                observed_rows=row_count,latest_observation_date=latest,
                headers=headers if len(headers)==2 and all(len(h)<40 for h in headers) else None)
    return dict(cycle="H1-430",fit=False,protocol=PROTOCOL,results=out,
                implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("folder",type=Path);p.add_argument("archives",type=Path)
    a=p.parse_args()
    print(json.dumps(compare(a.folder,a.archives),indent=2,sort_keys=True))
