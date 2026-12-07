"""Audit dated vintages across the Good Friday interval without hourly imputation."""
import argparse,csv,io,json
from datetime import date,timedelta
from decimal import Decimal,InvalidOperation
from hashlib import sha256
from pathlib import Path
PROTOCOL="7c7a0209269ffa4990a1beec5792a993f909067e"
D=date(2021,4,1); LO=date(2021,3,29)
STEM="https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=RRPONTSYD"

def inspect(b,v,amount):
    if not b:return "missing_download",0,None
    if len(b)>32768:return "invalid_size",0,None
    view=csv.DictReader(io.StringIO(b.decode("utf-8-sig",errors="replace")))
    col="RRPONTSYD_"+v.strftime("%Y%m%d")
    if view.fieldnames not in (["observation_date",col],["DATE",col]):
        return "wrong_or_missing_header",0,None
    pos={}
    try:
        for line in view:
            if None in line or None in line.values(): return "malformed_row",0,None
            obs=date.fromisoformat(next(iter(line.values())))
            if not LO<=obs<=min(D,v) or obs in pos:
                return "out_of_vintage_or_duplicate",0,None
            x=line[col]
            pos[obs]=None if x in (".","") else Decimal(x)
            if pos[obs] is not None and not pos[obs].is_finite():
                return "invalid_value",0,None
    except (ValueError,TypeError,InvalidOperation):return "invalid_value",0,None
    if not pos or not any(x is not None for x in pos.values()):return "empty_dataset",len(pos),None
    val=pos.get(D)
    return ("observation_absent" if val is None else "equal" if val*10**9==amount else "different",
            len(pos),max(pos).isoformat())

def bound(states):
    ordered={v:s for v,s in sorted(states.items()) if v>=D}
    first=min((v for v,s in ordered.items() if s=="equal"),default=None)
    before={v:s for v,s in ordered.items() if first is None or v<first}
    unexpected=[v.isoformat() for v,s in before.items() if s not in ("observation_absent","different")]
    different=[v.isoformat() for v,s in before.items() if s=="different"]
    last_absent=max((v for v,s in before.items() if s=="observation_absent"),default=None)
    return dict(first_exact_confirmed=None if first is None else first.isoformat(),
       first_exact_confirmed_delay_days=None if first is None else (first-D).days,
       later_absence_conflicts=[v.isoformat() for v,s in ordered.items() if first is not None and v>first and s=="observation_absent"],
       absence_through_verified_before_match=None if last_absent is None else last_absent.isoformat(),
       unverified_before_match=unexpected,earlier_nonmatching_values=different,
       exact_first_daily_vintage=first is not None and not unexpected and not different,
       publication_hour_qualified=False)

def checks():
    assert bound({D:"observation_absent",D+timedelta(days=1):"missing_download",D+timedelta(days=2):"equal"})["exact_first_daily_vintage"] is False
    b=b"observation_date,RRPONTSYD_20210331\n2021-03-31,1\n2021-04-01,2\n"
    assert inspect(b,D-timedelta(days=1),Decimal(2)*10**9)[0]=="out_of_vintage_or_duplicate"
    assert inspect(b.replace(b"20210331",b"20210401"),D,Decimal(2)*10**9)[0]=="equal"
    assert inspect(b.replace(b"20210331",b"20210401")+b"2021-04-01,2\n",D,Decimal(2)*10**9)[0]=="out_of_vintage_or_duplicate"

def audit(folder,archives):
    checks()
    raw=(archives/"exotic418/private/body").read_bytes()
    candidates=[r for r in json.loads(raw)["repo"]["operations"] if r["operationDate"]==str(D) and r["operationType"]=="Reverse Repo" and r["term"]=="Overnight" and not r["note"]]
    assert len(candidates)==1
    amount=Decimal(candidates[0]["totalAmtAccepted"])
    out={};states={}
    for offset in range(-1,6):
        v=D+timedelta(days=offset)
        p=archives/f"exotic433/private/{D}_{v}.csv" if offset<=0 else folder/f"{v}.csv"
        b=p.read_bytes() if p.exists() else b""
        s,n,latest=inspect(b,v,amount)
        states[v]=s
        out[v.isoformat()]=dict(status=s,source=f"{STEM}&cosd={LO}&coed={D}&vintage_date={v}&revision_date={v}",bytes=len(b),
          sha256=sha256(b).hexdigest(),row_count=n,latest_observation_date=latest,reused=offset<=0)
    return dict(cycle="H1-439",protocol=PROTOCOL,fit=False,observation=str(D),bounds=bound(states),
       results=out,ny_fed_archive_sha256=sha256(raw).hexdigest(),
       implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("folder",type=Path);p.add_argument("archives",type=Path)
    a=p.parse_args()
    print(json.dumps(audit(a.folder,a.archives),indent=2,sort_keys=True))
