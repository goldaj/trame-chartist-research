"""H1-617: as-published weekly claims joined to existing monthly G.17; no BTC fit."""
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path
from zoneinfo import ZoneInfo
import json
from industrynormal_d1 import DATA as G17
PROTOCOL="d9fd8f4e02f6f311dd4a1540890d3a2c8a7cdb53"
# date, initial advance/change/prior first, insured advance/change/prior first
CLAIMS=[
("20190117",(213000,-3000,216000),(1737000,18000,1722000)),
("20190214",(239000,4000,234000),(1773000,37000,1736000)),
("20190314",(229000,6000,223000),(1776000,18000,1755000)),
("20190411",(196000,-8000,202000),(1713000,-13000,1717000)),
("20190509",(228000,-2000,230000),(1684000,13000,1671000)),
("20190613",(222000,3000,218000),(1695000,2000,1682000))]
ET=ZoneInfo("America/New_York")
DAY=timedelta(days=1)
H=timedelta(hours=1)
def date(s): return datetime.strptime(s,"%Y%m%d")
def utc(d,h,m): return d.replace(hour=h,minute=m,tzinfo=ET).astimezone(timezone.utc)
def h1(t): return (t+H).replace(minute=0)+H
def d1(t): return (t+DAY).replace(hour=0,minute=0)
def vector(row, week):
    n,c,old=row
    previous=n-c
    assert min(n,old,previous)>0 and week.weekday()==5
    return dict(week_end=week.date().isoformat(),advance=n,change=c,previous_as_revised=previous,
        previous_as_initially_reported_in_pdf=old,revision=previous-old,
        relative_change=c/previous,change_vs_old=n-old)
def main():
    rows=[]
    for (sd,ini,ins),(gd,zone,ref,vals,_) in zip(CLAIMS,G17[:6]):
        d=date(sd); g=date(gd); u=utc(d,8,30); gu=utc(g,9,15)
        assert u<gu and d.weekday()==3 and gu.astimezone(ET).tzname()==zone
        i,j=vector(ini,d-5*DAY),vector(ins,d-12*DAY)
        age=int((h1(gu)-h1(u))/H)
        age_d=int((d1(gu)-d1(u))/DAY)
        assert age>0 and age_d>0
        pdf=("https://oui.doleta.gov/press/2019/"+sd[4:]+sd[2:4]+".pdf" if sd!="20190613"
            else "https://www.dol.gov/sites/dolgov/files/OPA/newsreleases/ui-claims/20190982.pdf")
        rows.append(dict(claims_pdf=pdf+"#page=1",g17_pdf=f"https://www.federalreserve.gov/releases/g17/{gd}/g17.pdf#page=1",
            claims_release_utc=u.isoformat(),g17_release_utc=gu.isoformat(),
            claims_h1=h1(u).isoformat(),g17_h1=h1(gu).isoformat(),
            claims_d1=d1(u).isoformat(),g17_d1=d1(gu).isoformat(),
            h1_gap_hours=age,d1_gap_days=age_d,within_7d_h1=age<168,within_7d_d1=age_d<7,
            still_within_7d_hours=168-age,
            industrial_reference_month=ref, industrial_total_pct=vals[0],initial_claims=i,insured_claims=j,
            opposed=i["change"]*j["change"]<0))
    print(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        source_module_sha256=sha256(Path(__file__).with_name("industrynormal_d1.py").read_bytes()).hexdigest(),
        pairs=rows,n=len(rows),opposed=sum(x["opposed"] for x in rows),
        n_joint_h1=sum(x["within_7d_h1"] for x in rows),n_joint_d1=sum(x["within_7d_d1"] for x in rows),
        no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()
