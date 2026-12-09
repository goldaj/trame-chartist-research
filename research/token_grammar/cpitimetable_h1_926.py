"""Audit announced national CPI release versus archive/headline availability."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone,timedelta
from hashlib import sha256
from pathlib import Path
from threading import Event
from urllib.request import build_opener,Request
from urllib.error import URLError
from zoneinfo import ZoneInfo
import json,re,sys
from lxml import html
from research.token_grammar.m2vintagepanel_h1_908 import NoRedirect
from research.token_grammar.worldcpihead_d1_822 import cpi_inputs,CPI_PIN
PROTOCOL="33606192c4e51a489555adb88d0efc19ae2ec70d"
BASE="https://www.bls.gov/"
EAST=ZoneInfo("America/New_York")

def acquire(f):
    stop=Event()
    def task(x):
        i,p=x
        uri=BASE+p;status={}
        if stop.is_set():return i,dict(url=uri,error="stopped-after-429")
        try:
            q=Request(uri,headers={"User-Agent":"TRAME historical CPI calendar research"})
            with build_opener(NoRedirect()).open(q,timeout=8) as r:
                assert r.geturl()==uri and r.status==200
                b=r.read(800*1024+1)
            assert len(b)<=800*1024
            (f/(i+".html")).write_bytes(b)
            status=dict(sha256=sha256(b).hexdigest(),bytes=len(b))
        except (URLError,TimeoutError,AssertionError) as e:
            code=getattr(e,"code",None)
            if code==429:stop.set()
            status=dict(error=type(e).__name__,status=code)
        return i,dict(url=uri,**status)
    cases=[(f"{i:02}","schedule/2021/"+f"{i:02}_sched_list.htm") for i in range(1,13)]
    cases.append(("prior","news.release/archives/cpi_08112021.htm"))
    with ThreadPoolExecutor(max_workers=2) as pool:
        a=dict(pool.map(task,cases))
    (f/"attempts.json").write_text(json.dumps(a,sort_keys=True)+"\n")

def issued(date,clock):
    return datetime.strptime(date+" "+clock,"%B %d, %Y %I:%M %p").replace(tzinfo=EAST).astimezone(timezone.utc)

def parse(b):
    h=html.fromstring(b)
    rows=[]
    for r in h.xpath("//tr"):
        a=[" ".join(v.text_content().split()) for v in r.xpath("./td")]
        if len(a)==3 and re.fullmatch(r"Consumer Price Index for [a-zA-Z]+ 20\d\d",a[2]):
            rows.append((a[0].split(", ",1)[-1],a[1],a[2]))
    if len(rows)!=1:raise ValueError(f"{len(rows)} exact CPI rows")
    full=" ".join(h.text_content().split())
    m=re.findall(r"Last Modified Date:\s*([A-Z][a-z]+ \d{1,2}, 20\d\d)",full)
    if len(m)!=1:raise ValueError(f"{len(m)} revision marks")
    d,hour,ref=rows[0]
    target=issued(d,hour)
    gate=datetime.strptime(m[0],"%B %d, %Y").replace(tzinfo=EAST)+timedelta(days=1)
    g=gate.astimezone(timezone.utc)
    return dict(observation=target.isoformat(),modified=m[0],asof=g.isoformat(),reference=ref,advance=g<target,
                assumed_payload_gate=(target+timedelta(minutes=90)).isoformat())

def tests():
    a=b"""<table><tr><td>Friday, March 12, 2021</td><td>08:30 AM</td><td>Consumer Price Index for February 2021</td></tr></table>Last Modified Date: March 9, 2021"""
    p=parse(a);assert p["advance"] and p["observation"]=="2021-03-12T13:30:00+00:00"
    assert not parse(a.replace(b"March 9,",b"March 13,"))["advance"]

def run(f,out):
    tests()
    a=json.loads((f/"attempts.json").read_text())
    payload_path=Path("printtime_sources/cpi-headline-2017-2021.json")
    t,_=cpi_inputs(payload_path)
    known={datetime.fromtimestamp(int(v),timezone.utc).isoformat() for v in t if datetime.fromtimestamp(int(v),timezone.utc).year==2021}
    schedule={}
    for i,rec in a.items():
        if "sha256" not in rec or i=="prior":continue
        raw=(f/(i+".html")).read_bytes();assert sha256(raw).hexdigest()==rec["sha256"]
        try:
            z=parse(raw)
            z["payload_in_pinned_corpus"]=z["assumed_payload_gate"] in known
            schedule[i]=z
        except ValueError as e:
            rec["parse_error"]=str(e)
    spot=None
    if "sha256" in a["prior"]:
        b=(f/"prior.html").read_bytes();assert sha256(b).hexdigest()==a["prior"]["sha256"]
        txt=" ".join(html.fromstring(b).text_content().split())
        m=re.search(r"Consumer Price Index for August 2021 is scheduled to be released on (?:Tuesday, )?(September \d+, 2021) at (\d{1,2}:\d{2} [ap]\.m\.)",txt,re.I)
        if m:
            dt=issued(m[1],m[2].replace(".","").upper())
            spot=dict(prior_source=a["prior"]["url"],planned=dt.isoformat(),
                      matches_september=dt.isoformat()==schedule.get("09",{}).get("observation"))
    advance=[s for s in schedule.values() if s["advance"]]
    eligible=[s for s in advance if s["payload_in_pinned_corpus"]]
    def predicted_grid(iso, hours):
        d=datetime.fromisoformat(iso)
        u=int(d.timestamp())
        q=hours*3600
        return (u+q-1)//q*q
    coverage={}
    for hours in (1,24):
        seen={predicted_grid(s["assumed_payload_gate"],hours) for s in advance
              if int(datetime.fromisoformat(s["asof"]).timestamp()) <= predicted_grid(s["assumed_payload_gate"],hours)-hours*3600}
        actual={predicted_grid(k,hours) for k in known}
        coverage[str(hours)]=dict(events=len(actual),correct=len(seen&actual),
            calendar_hits_without_qualified_payload=len(seen-actual),missing=len(actual-seen))
    result=dict(horizon_fixture=coverage,protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      attempts=a,schedule=schedule,spot=spot,payload_sha256=CPI_PIN,n_confirmed_payloads=len(known),
      verified_advance_match=len(eligible),matches_all_observed_before_filter=sum(v["payload_in_pinned_corpus"] for v in schedule.values()),
      early_but_payload_unqualified=sum(v["advance"] and not v["payload_in_pinned_corpus"] for v in schedule.values()),
      malformed_calendar_cells=len([k for k in a.values() if "parse_error" in k]),fit=False)
    # Browser-independent visual transcript of three official archival checks.
    # These are kept separate from the machine-verified monthly artifacts.
    supplement = (
      ("https://www.bls.gov/news.release/archives/cpi_02102021.htm", "February 12, 2021",
       "March 10, 2021", "08:30 AM"),
      ("https://www.bls.gov/schedule/2021/04_sched_list.htm", "April 07, 2021",
       "April 13, 2021", "08:30 AM"),
      ("https://www.bls.gov/news.release/archives/cpi_07132021.htm", "July 14, 2021",
       "August 11, 2021", "08:30 AM"),
    )
    manual=[]
    for src,day,d,h in supplement:
        asof=issued(day,"12:00 AM");at=issued(d,h)
        gate=(at+timedelta(minutes=90)).isoformat()
        assert asof<at and gate in known
        manual.append(dict(source=src,asof=asof.isoformat(),observation=at.isoformat(),assumed_payload_gate=gate))
    result["manual_spot"] = dict(source="https://www.bls.gov/news.release/archives/cpi_08112021.htm",
       observed_text_advertises="2021-09-14T12:30:00+00:00",matches_cached_month=schedule.get("09",{}).get("observation")=="2021-09-14T12:30:00+00:00")
    result["manual_supplement"]=manual
    result["archive_with_supplement_matches"]=len({s["assumed_payload_gate"] for s in eligible+manual})
    out.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    f,out=map(Path,sys.argv[1:3])
    if "--acquire" in sys.argv:acquire(f)
    run(f,out)
