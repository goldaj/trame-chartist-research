"""H1-643: original JOLTS rate prints and as-of CES timing."""
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path
import json
from zoneinfo import ZoneInfo
from research.s3r_exotic.workprint_source import parse
P="4f8f0b9a934061dd89f5a668dfbb7068bbad9e43"
DATA=[["01082019","12072018","2018-11","EST",[4.4,3.8,2.3,1.2],[4.5,4,2.3,1.2]],["02122019","01042019","2018-12","EST",[4.7,3.9,2.3,1.1],[4.6,3.9,2.3,1.2]],["03152019","02012019","2019-01","EDT",[4.8,3.9,2.3,1.1],[4.7,3.8,2.3,1.2]],["04092019","03082019","2019-02","EDT",[4.5,3.8,2.3,1.2],[4.8,3.9,2.3,1.1]],["05072019","04052019","2019-03","EDT",[4.7,3.8,2.3,1.1],[4.5,3.8,2.3,1.2]],["06102019","05032019","2019-04","EDT",[4.7,3.9,2.3,1.2],[4.7,3.8,2.3,1.1]]]
NAMES=("openings","hires","quits","layoffs_and_discharges")
H=timedelta(hours=1)
D=timedelta(days=1)
def utc(day,h,m):
    return datetime.strptime(day,"%m%d%Y").replace(hour=h,minute=m,tzinfo=ZoneInfo("America/New_York")).astimezone(timezone.utc)
def gate(t,k):
    t=t+H
    return (t+H).replace(minute=0) if k==H else (t+D).replace(hour=0,minute=0)
def main():
    rows=[];revs=[]
    for i,(r,d,m,z,current,previous) in enumerate(DATA):
        assert len(current)==len(previous)==len(NAMES) and min(current)>0 and min(previous)>0
        j=utc(r,10,0);c=utc(d,8,30)
        assert j.astimezone(ZoneInfo("America/New_York")).tzname()==z and j>c
        assert (c.replace(day=1)-D).strftime("%Y-%m")==m and j.year<2022
        jp=f"https://www.bls.gov/news.release/archives/jolts_{r}.htm"
        cp=f"https://www.bls.gov/news.release/archives/empsit_{d}.htm"
        f=Path("workprint_sources")/f"empsit_{d}.htm.prefix"
        raw=f.read_bytes();s,why=parse(raw,c.date().isoformat())
        assert s and s["time_et"]=="08:30",why
        rows.append(dict(month=m,jolts_url=jp,ces_url=cp,jolts_utc=j.isoformat(),ces_utc=c.isoformat(),
           ces_prefix_sha256=sha256(raw).hexdigest(),
           headline_payroll_jobs=s["payroll"],jolts_sa_pct=dict(zip(NAMES,current)),
           previous_vintage_sa_pct=dict(zip(NAMES,previous)),quit_to_layoff=round(current[2]/current[3],6),
           h1_gate=gate(j,H).isoformat(),d1_gate=gate(j,D).isoformat(),
           h1_delay_from_ces=(gate(j,H)-gate(c,H))//H,adjacent_annual_methodology_change=(r=="03152019")))
        if i:
            for name,a,b in zip(NAMES,DATA[i-1][4],previous):
                if a!=b:revs.append(dict(month=DATA[i-1][2],field=name,initial=a,reprinted=b,available=j.isoformat(),url=jp))
    assert len(rows)==len({r["month"] for r in rows})==6
    print(json.dumps(dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        rows=rows,adjacent_changes=revs,market_data_read=False,no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()
