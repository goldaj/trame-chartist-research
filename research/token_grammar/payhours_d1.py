"""Read printed payroll wages and hours from the five cached December vintages."""
from datetime import datetime
from hashlib import sha256
import json,re
from pathlib import Path
from zoneinfo import ZoneInfo
PROTOCOL="a7d2bc9b130c40dece7c3b2c88be3c20a9e7b9c1"
DATES=("12082017","12072018","12062019","12042020","12032021")
EARN=re.compile(r"average hourly earnings for all employees on private nonfarm payrolls (increased|rose|decreased|fell) by (\d+) cents to \$(\d+(?:\.\d+)?)",re.I)
HOURS=re.compile(r"average workweek for all employees on private nonfarm payrolls (?:(increased|rose|decreased|fell) by (\d+(?:\.\d+)?) hours? to |(?:was|remained) unchanged at )(\d+(?:\.\d+)?) hours",re.I)
CLOCK=re.compile(r"8:30 a\.m\. \((ET|EST)\) Friday, December (\d{1,2}), (20\d\d)")
CORRECTION=re.compile(r"(?:this (?:news )?release (?:was|has been) (?:corrected|reissued)|correction was made|reissued on)",re.I)
def extracts(text):
    z=" ".join(text.split())
    a=EARN.findall(z);b=HOURS.findall(z);c=CLOCK.findall(z)
    assert len(a)==len(b)==len(c)==1
    def parse(p,d):
        v=float(p[2]);step=float(p[1] or "0")/d
        return v,-step if p[0].lower() in {"decreased","fell"} else step
    return parse(a[0],100),parse(b[0],1),c[0],bool(CORRECTION.search(z))
def check():
    x="Average hourly earnings for all employees on private nonfarm payrolls fell by 5 cents to $30.00. The average workweek for all employees on private nonfarm payrolls was unchanged at 34.8 hours. 8:30 a.m. (ET) Friday, December 3, 2021"
    assert extracts(x)[:2]==((30.,-.05),(34.8,0.))
    assert extracts(x+" This news release was corrected.")[3]
def run(out):
    check();d={};folder=Path("workprint_sources")
    for k in DATES:
        f=folder/f"empsit_{k}.htm.prefix";raw=f.read_bytes()
        (w,dx),(h,dy),(tz,day,year),mark=extracts(raw.decode("utf-8",errors="strict"))
        date=datetime.strptime(k,"%m%d%Y")
        assert int(day)==date.day and int(year)==date.year
        utc=date.replace(hour=8,minute=30,tzinfo=ZoneInfo("America/New_York")).astimezone(ZoneInfo("UTC"))
        a=w/(w-dx);b=h/(h-dy)
        d[k]=dict(sha256=sha256(raw).hexdigest(),printed_tz=tz,release_utc=utc.isoformat(),correction_marker_in_prefix=mark,
                  wage_announced=w,hours_announced=h,wage_delta=dx,hours_delta=dy,
                  wage_change_pct=round(100*(a-1),8),hours_change_pct=round(100*(b-1),8),
                  wage_times_hours_change_pct=round(100*(a*b-1),8))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      editions=d,hours_and_wage_opposite=sum(z["wage_delta"]*z["hours_delta"]<0 for z in d.values()),
      wage_vs_weekly_flip=sum(z["wage_delta"]*z["wage_times_hours_change_pct"]<0 for z in d.values()),btc_fit=False)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
