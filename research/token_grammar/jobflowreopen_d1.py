"""D1-561: original JOLTS first half of calendar 2021."""
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path
import html,json,re,math
from zoneinfo import ZoneInfo
from research.s3r_exotic.workprint_source import parse,EMBARGO
P="f9741267fb971a8b53a0b5e40f73c5b0baa8b509"
from research.token_grammar.jobflowrebound_d1 import DATA as EARLY
LATE=[["01122021","12042020","2020-11","ET",[4.4,4.2,2.2,1.4],[4.5,4.2,2.2,1.2]],["02092021","01082021","2020-12","ET",[4.5,3.9,2.3,1.3],[4.4,4.2,2.2,1.4]],["03112021","02052021","2021-01","ET",[4.6,3.7,2.3,1.2],[4.5,3.8,2.4,1.3]],["04062021","03052021","2021-02","ET",[4.9,4,2.3,1.2],[4.7,3.8,2.3,1.2]],["05112021","04022021","2021-03","ET",[5.3,4.2,2.4,1],[5,4,2.4,1.2]],["06082021","05072021","2021-04","ET",[6,4.2,2.7,1],[5.4,4.2,2.5,1.1]]]
DATA=EARLY+LATE
NAMES=("openings","hires","quits","layoffs_and_discharges")
H=timedelta(hours=1)
D=timedelta(days=1)
def utc(day,h,m):
    return datetime.strptime(day,"%m%d%Y").replace(hour=h,minute=m,tzinfo=ZoneInfo("America/New_York")).astimezone(timezone.utc)
def gate(t,k):
    t=t+H
    return (t+H).replace(minute=0) if k==H else (t+D).replace(hour=0,minute=0)
def main():
    rows=[];revs=[];same_day=[]
    calendar=set(json.loads(Path("workprint_sources/empsit-dates-2017-2021.json").read_text()))
    for i,(r,d,m,z,current,previous) in enumerate(DATA):
        assert len(current)==len(previous)==len(NAMES) and min(current)>0 and min(previous)>0
        j=utc(r,10,0);c=utc(d,8,30)
        assert (z=='ET' or j.astimezone(ZoneInfo('America/New_York')).tzname()==z) and j>c
        assert (c.replace(day=1)-D).strftime("%Y-%m")==m and j.year<2022
        if i>=24 and j.date().isoformat() in calendar:same_day.append(j.date().isoformat())
        jp=f"https://www.bls.gov/news.release/archives/jolts_{r}.htm"
        cp=f"https://www.bls.gov/news.release/archives/empsit_{d}.htm"
        f=Path("workprint_sources")/f"empsit_{d}.htm.prefix"
        raw=f.read_bytes();s,why=parse(raw,c.date().isoformat())
        normalized=" ".join(html.unescape(re.sub(r"<[^>]+>"," ",raw.decode("utf-8","replace"))).split())
        match=EMBARGO.search(normalized)
        assert match and match[1]=="8:30" and datetime.strptime(match[3],"%B %d, %Y").date()==c.date()
        assert match[2]=="ET" or match[2]==c.astimezone(ZoneInfo("America/New_York")).tzname()
        rows.append(dict(month=m,jolts_url=jp,ces_url=cp,jolts_utc=j.isoformat(),ces_utc=c.isoformat(),
           ces_prefix_sha256=sha256(raw).hexdigest(),
           headline_payroll_jobs=s["payroll"] if s else None,headline_rejection=why,jolts_sa_pct=dict(zip(NAMES,current)),
           previous_vintage_sa_pct=dict(zip(NAMES,previous)),quit_to_layoff=round(current[2]/current[3],6),
           h1_gate=gate(j,H).isoformat(),d1_gate=gate(j,D).isoformat(),
           h1_delay_from_ces=(gate(j,H)-gate(c,H))//H,d1_delay_from_ces=(gate(j,D)-gate(c,D))//D,adjacent_annual_methodology_change=(r in ("03152019","03172020","03112021"))))
        if i>=24:
            for name,a,b in zip(NAMES,DATA[i-1][4],previous):
                if a!=b:revs.append(dict(month=DATA[i-1][2],field=name,initial=a,reprinted=b,available=j.isoformat(),url=jp))
    assert len(rows)==len({r["month"] for r in rows})==30
    months=[int(r["month"][:4])*12+int(r["month"][5:]) for r in rows]
    assert all(b-a==1 for a,b in zip(months,months[1:]))
    def decompose(a,b):
        q=math.log(b[2]/a[2]);l=-math.log(b[3]/a[3])
        assert math.isclose(q+l,math.log((b[2]/b[3])/(a[2]/a[3])),rel_tol=0,abs_tol=1e-12)
        return dict(log_delta_ratio=q+l,from_quits=q,from_layoffs=l)
    legs=[dict(month=d[2],**decompose(c[4],d[4])) for c,d in zip(LATE,LATE[1:])]
    print(json.dumps(dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        rows=rows,new_editions=len(LATE),log_ratio_span=decompose(LATE[0][4],LATE[-1][4]),log_ratio_steps=legs,first_ratio_below_one=next((r["month"] for r in rows if r["quit_to_layoff"]<1),None),adjacent_changes_in_new_editions=revs,same_day_ces_new_editions=same_day,market_data_read=False,no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()
