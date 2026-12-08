"""D1-560: initial JOLTS through the end of calendar 2020."""
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path
import html,json,re
from zoneinfo import ZoneInfo
from research.s3r_exotic.workprint_source import parse,EMBARGO
P="f21232032db080bf0a3a12d3356a3644802d60a6"
from research.token_grammar.jobflowcrisis_h1 import DATA as EARLY
LATE=[["07072020","06052020","2020-05","EDT",[3.9,4.9,1.6,1.4],[3.7,3.1,1.4,5.9]],["08102020","07022020","2020-06","ET",[4.1,4.9,1.9,1.4],[3.9,5.4,1.6,1.4]],["09092020","08072020","2020-07","ET",[4.5,4.1,2.1,1.2],[4.2,5.1,1.9,1.4]],["10062020","09042020","2020-08","ET",[4.4,4.2,2,1],[4.6,4.2,2.1,1.3]],["11102020","10022020","2020-09","ET",[4.3,4.1,2.1,0.9],[4.3,4.2,2,1.1]],["12092020","11062020","2020-10","ET",[4.5,4.1,2.2,1.2],[4.4,4.2,2.2,1]]]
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
        if i>=18 and j.date().isoformat() in calendar:same_day.append(j.date().isoformat())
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
           h1_delay_from_ces=(gate(j,H)-gate(c,H))//H,d1_delay_from_ces=(gate(j,D)-gate(c,D))//D,adjacent_annual_methodology_change=(r in ("03152019","03172020"))))
        if i>=18:
            for name,a,b in zip(NAMES,DATA[i-1][4],previous):
                if a!=b:revs.append(dict(month=DATA[i-1][2],field=name,initial=a,reprinted=b,available=j.isoformat(),url=jp))
    assert len(rows)==len({r["month"] for r in rows})==24
    months=[int(r["month"][:4])*12+int(r["month"][5:]) for r in rows]
    assert all(b-a==1 for a,b in zip(months,months[1:]))
    under=next(i for i,r in enumerate(rows) if r["quit_to_layoff"]<1)
    above=next(r for r in rows[under+1:] if r["quit_to_layoff"]>1)
    print(json.dumps(dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        rows=rows,new_editions=len(LATE),first_rebound_above_one=above,first_ratio_below_one=next((r["month"] for r in rows if r["quit_to_layoff"]<1),None),adjacent_changes_in_new_editions=revs,same_day_ces_new_editions=same_day,market_data_read=False,no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()
