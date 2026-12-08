"""D1-558: complete JOLTS news released in calendar 2019."""
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path
import html,json,re
from zoneinfo import ZoneInfo
from research.s3r_exotic.workprint_source import parse,EMBARGO
P="fec1c84e46d4699bb07e25b82ca3e1daaf7d17a4"
from research.token_grammar.jobflowclock_h1 import DATA as EARLY
LATE=[["07092019","06072019","2019-05","EDT",[4.6,3.8,2.3,1.2],[4.7,4,2.3,1.2]],["08062019","07052019","2019-06","EDT",[4.6,3.8,2.3,1.1],[4.7,3.8,2.3,1.2]],["09102019","08022019","2019-07","EDT",[4.5,3.9,2.4,1.2],[4.6,3.8,2.3,1.1]],["10092019","09062019","2019-08","EDT",[4.4,3.8,2.3,1.2],[4.5,3.9,2.4,1.2]],["11052019","10042019","2019-09","EST",[4.4,3.9,2.3,1.3],[4.6,3.9,2.4,1.2]],["12172019","11012019","2019-10","EST",[4.6,3.8,2.3,1.2],[4.4,3.9,2.3,1.3]]]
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
        assert j.astimezone(ZoneInfo("America/New_York")).tzname()==z and j>c
        assert (c.replace(day=1)-D).strftime("%Y-%m")==m and j.year<2022
        if i>=6 and j.date().isoformat() in calendar:same_day.append(j.date().isoformat())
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
           h1_delay_from_ces=(gate(j,H)-gate(c,H))//H,d1_delay_from_ces=(gate(j,D)-gate(c,D))//D,adjacent_annual_methodology_change=(r=="03152019")))
        if i>=6:
            for name,a,b in zip(NAMES,DATA[i-1][4],previous):
                if a!=b:revs.append(dict(month=DATA[i-1][2],field=name,initial=a,reprinted=b,available=j.isoformat(),url=jp))
    assert len(rows)==len({r["month"] for r in rows})==12
    months=[int(r["month"][:4])*12+int(r["month"][5:]) for r in rows]
    assert all(b-a==1 for a,b in zip(months,months[1:]))
    print(json.dumps(dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        rows=rows,new_editions=len(LATE),adjacent_changes_in_new_editions=revs,same_day_ces_new_editions=same_day,market_data_read=False,no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()
