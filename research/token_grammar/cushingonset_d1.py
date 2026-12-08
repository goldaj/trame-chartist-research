"""D1-586: read dated EIA vintage workbooks, never market data."""
from datetime import date, datetime, time, timedelta, timezone
from hashlib import sha256
import json
from pathlib import Path
from zoneinfo import ZoneInfo
from openpyxl import load_workbook

PROTOCOL="9490acd5cf9ca4b1a0a3a0fcb26652c1819a5719"
SOURCES=(
("2020_04_15","2020-04-10","a87175a4d19cc59aaf22de869047f863b6c596e289af35e4497dafacf35e4ba5"),
("2020_04_22","2020-04-17","c830ce7c5a73ddac50846bfc7729b7d7e84a49275c2e7db0fa3af629772fcb5f"),
("2020_04_29","2020-04-24","09b9797a205b459d92caed34ef7420e55d5e7c9b7c5a507d0eb87399d3a1c5d1"),
("2020_05_28","2020-05-22","7b435dcd9643d58f014a3ad810f3a5eeca10bbf867ddcfa465b7048dcb3d2c83"),
("2020_06_03","2020-05-29","791ec8155fd108c29df4b13149126a1a6a97750862d55e47c65888290316e374"),
)
def gate(day):
    cut=datetime.combine(day+timedelta(days=1),time(),ZoneInfo("America/New_York"))
    return (cut.astimezone(timezone.utc).date()+timedelta(days=1)).isoformat()

def value(s,day,kind):
    rows=[r[0].row for r in s.iter_rows(min_col=1,max_col=1)
          if (str(r[0].value).startswith("Cushing") if kind=="cushing" else r[0].value=="U.S. TOTAL")]
    if not rows:return None
    r,=rows
    c,=[x.column for x in s[r] if isinstance(x.value,datetime) and x.value.date()==day]
    assert all(f in str(s.cell(r+k,1).value) for k,f in ((3,"Net stocks"),(4,"Working storage capacity"),(5,"Net stocks percent")))
    n,w,p=(s.cell(r+k,c).value for k in (3,4,5))
    assert abs(n/w-p)<1e-10
    return dict(net=n,capacity=w,ratio=p,pct_cell=s.cell(r+5,c).coordinate)
def run(folder):
    assert gate(date(2020,4,8))=="2020-04-10"
    assert gate(date(2020,1,7))=="2020-01-09"
    editions=[]
    for d,day,h in SOURCES:
        p=folder/f"{d}.xlsx"
        assert sha256(p.read_bytes()).hexdigest()==h
        s=load_workbook(p,data_only=True)["Crude oil storage capacity"]
        obs=date.fromisoformat(day)
        a,b=(value(s,obs,k) for k in ("cushing","national"))
        assert a is None or a["pct_cell"]!=b["pct_cell"]
        editions.append(dict(release=d.replace("_","-"),week=day,first_safe_utc_origin=gate(date.fromisoformat(d.replace("_","-"))),
            cushing=a,national=b,relative=a["ratio"]/b["ratio"] if a else None,
            replayed_may_22={k:value(s,date(2020,5,22),k) for k in ("cushing","national")} if d=="2020_06_03" else None,
            sha256=h,workbook=f"https://www.eia.gov/petroleum/supply/weekly/archive/2020/{d}/wcrudeoilstorage.xlsx"))
    audit=editions[-1]["replayed_may_22"]
    diff={k:100*(audit[k]["ratio"]-editions[-2][k]["ratio"]) for k in audit}
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        editions=editions,complete_pairs=sum(r["cushing"] is not None for r in editions),
        may_22_revision_pp=diff,predictive_fit=False)
if __name__=="__main__":
    import sys
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
