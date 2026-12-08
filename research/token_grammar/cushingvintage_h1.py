"""H1-671: read dated EIA vintage workbooks, never market data."""
from datetime import date, datetime, time, timedelta, timezone
from hashlib import sha256
import json
from pathlib import Path
from zoneinfo import ZoneInfo
from openpyxl import load_workbook

PROTOCOL="014c3462b17d1636cb036774d80506a8b295f877"
SOURCES=(
("2020_04_08","2020-04-03","f42fe732b1d0e2c583e55e24c6a6a4d2b89102da20cb11eb925055f205c2cbfe"),
("2020_05_06","2020-05-01","a1417f9c3cd34d269daefeb64a25642cd27fa36791b58ef1e673e7291e522c23"),
("2020_06_24","2020-06-19","d8e5adb16ce9ebb6436fc7526dc0bd93a632e8e532a0b60aad7674bcabc17349"),
)
def gate(day):
    cut=datetime.combine(day+timedelta(days=1),time(),ZoneInfo("America/New_York"))
    return (cut.astimezone(timezone.utc)+timedelta(hours=1)).isoformat()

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
    assert gate(date(2020,4,8))=="2020-04-09T05:00:00+00:00"
    assert gate(date(2020,1,7))=="2020-01-08T06:00:00+00:00"
    editions=[]
    for d,day,h in SOURCES:
        p=folder/f"{d}.xlsx"
        assert sha256(p.read_bytes()).hexdigest()==h
        s=load_workbook(p,data_only=True)["Crude oil storage capacity"]
        obs=date.fromisoformat(day)
        a,b=(value(s,obs,k) for k in ("cushing","national"))
        editions.append(dict(release=d.replace("_","-"),week=day,first_safe_hour=gate(date.fromisoformat(d.replace("_","-"))),
            cushing=a,national=b,replayed_may_1=value(s,date(2020,5,1),"cushing") if d=="2020_06_24" else None,
            sha256=h,workbook=f"https://www.eia.gov/petroleum/supply/weekly/archive/2020/{d}/wcrudeoilstorage.xlsx"))
    assert [r["cushing"] is not None for r in editions]==[False,True,True]
    assert editions[1]["cushing"]["capacity"]!=editions[2]["replayed_may_1"]["capacity"]
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        editions=editions,complete_pairs=2,predictive_fit=False)
if __name__=="__main__":
    import sys
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
