"""Calendar-only fixture; no index or ETF price access."""
import json,sys
from datetime import date,datetime,timedelta,timezone
from hashlib import sha256
from pathlib import Path
from zoneinfo import ZoneInfo
PROTOCOL="aab1f32d6150ecfe15d9d5ea4e98b07c6f012e77"
EAST=ZoneInfo("America/New_York")
HOLIDAYS={date(2021,11,25)}
EARLY={date(2016,11,25),date(2021,11,26)}
SOURCES={
 "index":"https://fred.stlouisfed.org/data/SP500",
 "issuer":"https://www.ssga.com/us/en/intermediary/etfs/state-street-spdr-sp-500-etf-trust-spy",
 "issuer_terms":"https://www.ssga.com/us/en/footer/terms-and-conditions",
 "session":"https://www.nyse.com/trade/hours-calendars",
 "2016":"https://ir.theice.com/press/news-details/2014/NYSE-Group-2016-Holiday-Calendar-and-Early-Closings/default.aspx",
 "2021":"https://ir.theice.com/press/news-details/2020/NYSE-Group-Announces-2021-2022-and-2023-Holiday-and-Early-Closings-Calendar/default.aspx",
 "proxy_feed":"https://docs.alpaca.markets/us/docs/market-data-faq"}


def at(d,h,m=0):
    return datetime(d.year,d.month,d.day,h,m,tzinfo=EAST).astimezone(timezone.utc)


def schedule(d,naive=False):
    if d.weekday()>=5 or (d in HOLIDAYS and not naive):
        return None
    return at(d,9,30),at(d,13 if (d in EARLY and not naive) else 16)


def phase(t,a):
    if a is None:return "closed"
    u,v=a
    if t<u:return "pre"
    if t<v:return "core"
    if t<v+timedelta(hours=1):return "closing_pending"
    return "post"


def collect(d):
    midnight=datetime(d.year,d.month,d.day,tzinfo=timezone.utc)
    a=schedule(d);b=schedule(d,True)
    isos=lambda t:t.isoformat()
    count=0;fake=0
    for j in range(24):
        t=midnight+timedelta(hours=j)
        f=phase(t,a);g=phase(t,b)
        count+=f!=g
        fake+=f!="core" and g=="core"
    item=dict(day=d.isoformat(),utc_hour_of_ny_midnight=at(d,0).hour,
              naive_phase_disagreements=count,naive_fake_core_hour_origins=fake,
              naive_first_h1_available=isos(b[1]+timedelta(hours=1)) if b else None)
    if a is None:
        item.update(session="holiday" if d in HOLIDAYS else "weekend",minutes=0,
                    false_midnight_availability=False)
    else:
        u,v=a
        item.update(session="short" if d in EARLY else "normal",
                    open_utc=isos(u),close_utc=isos(v),first_h1_available=isos(v+timedelta(hours=1)),
                    minutes=int((v-u).total_seconds()//60),false_midnight_availability=midnight<v)
    return item


def run(out):
    span=lambda d,n:[date.fromisoformat(d)+timedelta(days=k) for k in range(n)]
    ds=span("2020-03-13",4)+span("2021-11-05",4)+span("2021-11-22",8)
    ds+=list(map(date.fromisoformat,["2016-11-04","2016-11-07","2016-11-25"]))
    rows={d.isoformat():collect(d) for d in sorted(ds)}
    assert rows["2016-11-04"]["open_utc"][11:16]=="13:30"
    assert rows["2016-11-07"]["open_utc"][11:16]=="14:30"
    assert rows["2020-03-13"]["open_utc"][11:16]==rows["2020-03-16"]["open_utc"][11:16]=="13:30"
    assert rows["2021-11-05"]["close_utc"][11:16]=="20:00"
    assert rows["2021-11-08"]["close_utc"][11:16]=="21:00"
    assert rows["2021-11-26"]["close_utc"][11:16]=="18:00" and rows["2021-11-26"]["minutes"]==210
    assert rows["2021-11-25"]["session"]=="holiday" and rows["2021-11-25"]["naive_fake_core_hour_origins"]==6
    info=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
              prices=False,forecast=False,sources=SOURCES,fixtures=rows,
              total_false_midnight_availability=sum(x["false_midnight_availability"] for x in rows.values()),
              total_naive_false_core_hour_origins=sum(x["naive_fake_core_hour_origins"] for x in rows.values()))
    out.write_text(json.dumps(info,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    run(Path(sys.argv[1]))
