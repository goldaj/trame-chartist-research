"""CFTCCLOCK: separate position dates from evidence of publication."""
import argparse
from collections import Counter
from datetime import date, datetime, time, timedelta, timezone
from hashlib import sha256
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

PROTOCOL="e724f07c27a346d241e325266641b342aa610279"
PIN="e54d34d2506cafa5266910eefa3a443184c45d7d7c1da1a54a33afe738711963"
NY=ZoneInfo("America/New_York")
FIELDS=("cftc_contract_market_code","report_date_as_yyyy_mm_dd","open_interest_all",
        "lev_money_positions_long","lev_money_positions_short")
URL="https://publicreporting.cftc.gov/resource/gpe5-46if.json?"+urlencode(
    {"$select":",".join(FIELDS),
     "$where":"cftc_contract_market_code='133741' AND report_date_as_yyyy_mm_dd<'2022-01-01T00:00:00'",
     "$order":"report_date_as_yyyy_mm_dd ASC","$limit":"250"})
SHUTDOWN="https://www.cftc.gov/PressRoom/PressReleases/7864-19"
APRIL="https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2018/futures/financial_lf041018.htm"


def parse(blob):
    assert len(blob)==37083 and sha256(blob).hexdigest()==PIN
    z=json.loads(blob)
    days={}
    for o in z:
        assert set(o)==set(FIELDS) and o[FIELDS[0]]=="133741"
        d=date.fromisoformat(o[FIELDS[1]][:10])
        assert o[FIELDS[1]][10:]=="T00:00:00.000" and date(2018,1,1)<=d<date(2022,1,1)
        n,l,s=(int(o[k]) for k in FIELDS[2:])
        assert 0<=l<=n and 0<=s<=n and n>0 and d not in days
        days[d]=(n,l,s)
    assert len(days)==195 and list(days)==sorted(days)
    assert days[date(2018,4,10)]==(1702,902,1108)
    return days


def assumed_at(day):
    d=day+timedelta(days=(4-day.weekday())%7)
    return datetime.combine(d,time(15,30),NY).astimezone(timezone.utc)


def released(day,verified,origin):
    return day in verified and verified[day]<=origin


def check():
    a=date(2018,4,10)
    r=assumed_at(a)
    assert r.isoformat()=="2018-04-13T19:30:00+00:00"
    assert not released(a,{},r+timedelta(days=1))
    # Synthetic proof fixture; not a claim that the actual source published on this minute.
    fake={a:r}
    assert not released(a,fake,r-timedelta(minutes=30))
    assert released(a,fake,r+timedelta(minutes=30))
    s=date(2018,12,24)
    assert assumed_at(s).date()==date(2018,12,28)
    announced=assumed_at(date(2019,2,1))
    assert (announced-assumed_at(s)).days==35
    assert not released(s,{},announced+timedelta(minutes=30))


def run(path,out,fetch):
    check()
    if fetch and not path.exists():
        with urlopen(Request(URL,headers={"User-Agent":"TRAME-historical-research/1"}),timeout=15) as fd:
            assert fd.status==200 and fd.geturl()==URL
            blob=fd.read(100001)
        assert len(blob)<=100000
        parse(blob)
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(blob)
    days=parse(path.read_bytes())
    gaps=Counter((b-a).days for a,b in zip(days,list(days)[1:]))
    out.mkdir(parents=True,exist_ok=True)
    stats=dict(protocol=PROTOCOL,source_sha256=PIN,source_url=URL,n=len(days),by_year=dict(Counter(d.year for d in days)),
        weekdays=dict(Counter(d.weekday() for d in days)),calendar_gap_days=dict(gaps),
        first_position_date=min(days).isoformat(),last_position_date=max(days).isoformat(),
        direct_first_release_times_confirmed=0,shutdown_schedule_url=SHUTDOWN,
        archive_example_url=APRIL,fixture_april_2018_net_percent=100*(902-1108)/1702,
        naive_schedule_gap_days=35,trained=False,
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    (out/"metrics.json").write_text(json.dumps(stats,indent=2,sort_keys=True)+"\n")
    print(json.dumps(stats,sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--input",type=Path,default=Path("cot_sources/cme_133741_pre2022.json"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    run(a.input,a.out,a.fetch)
