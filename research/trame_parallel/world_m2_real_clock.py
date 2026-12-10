"""Align first monthly M2 and CPI editions before constructing real M2 growth."""
from collections import Counter
import json,re,sys
from hashlib import sha256
from pathlib import Path
from datetime import datetime,time,timedelta,timezone
from zoneinfo import ZoneInfo
from research.token_grammar.m2vintagepanel_h1_908 import DATES,parse
from research.trame_parallel.world_cpi_complete import STEMS
from research.trame_parallel.world_cpi_leader import PIN,read
TZ=ZoneInfo("America/New_York")
def key(d):return d.year*12+d.month-1
def classify(v):return int(v>.05)-int(v<-.05)
def real(g,i):
    return 100*((1+g/100)/(1+i/100)-1)
def run(root):
    m0=root/"experiments-local/m2vintagepanel908/source"
    m1=root/"experiments-local/world_cpi_complete/raw";c0=root/"printtime_sources"
    manifest=(c0/"cpi-headline-2017-2021.json").read_bytes()
    assert sha256(manifest).hexdigest()==PIN
    cbook={};pins={};mbook={}
    for row,(gate,_,_) in zip(json.loads(manifest)["rows"],read(c0),strict=True):
        f=c0/(row["source"].rsplit("/",1)[1]+".prefix")
        raw=f.read_bytes();assert sha256(raw).hexdigest()==row["prefix_sha256"]
        pair=re.search(r'<title>\s*Consumer Price Index News Release\s*-\s*(\d{4}) M(\d{1,2}) Results',raw.decode("utf8","replace"),re.I)
        if pair:k=int(pair[1])*12+int(pair[2])-1
        else:
            title=re.search(r"CONSUMER PRICE INDEX[^A-Z\n]{1,14}(JANUARY|FEBRUARY|MARCH|APRIL|MAY|JUNE|JULY|AUGUST|SEPTEMBER|OCTOBER|NOVEMBER|DECEMBER) (20\d{2})",raw.decode("utf8","replace"))
            if not title:continue
            k=key(datetime.strptime(title[1].title()+" "+title[2],"%B %Y"))
        assert k==key(gate.astimezone(TZ))-1 and k not in cbook
        cbook[k]=(gate,float(row["headline_pct"]))
    for stem,initial,obs,reissue,_,headline,scope,pin in STEMS:
        f=m1/(stem+".htm");assert sha256(f.read_bytes()).hexdigest()==pin and "table 1" not in scope.lower()
        d=datetime.strptime(obs.title(),"%B %Y");k=key(d)
        cast=datetime.combine(datetime.fromisoformat(reissue).date()+timedelta(days=1),time(),TZ)
        assert k not in cbook;cbook[k]=(cast,float(headline));pins["cpi-"+stem]=pin
    for d in DATES:
        f=m0/(d+".html");raw=f.read_bytes();b,k,gate,explicit=parse(raw,d)
        if explicit is None:gate=datetime.combine(datetime.strptime(d,"%Y%m%d").date()+timedelta(days=1),time(),TZ)
        mbook[k]=(gate,100*(b[k]/b[k-1]-1));pins["m2-"+d]=sha256(raw).hexdigest()
    match=mbook.keys()&cbook.keys()
    e=Counter()
    for k in match:
        t,g=mbook[k];v,i=cbook[k]
        e["pairs"]+=1;e["cpi_before_m2"]+=v<t;e["real_vs_nominal"]+=classify(g)!=classify(real(g,i))
    t=datetime(2021,1,1,tzinfo=timezone.utc);end=datetime(2022,1,1,tzinfo=timezone.utc)
    q=Counter()
    while t<end:
        m=[k for k,(g,_) in mbook.items() if g<=t]
        c=[k for k,(g,_) in cbook.items() if g<=t]
        if m and c and max(m) in c:
            km=max(m);kc=max(c);g=mbook[km][1]
            a,b=real(g,cbook[km][1]),real(g,cbook[kc][1])
            q["n"]+=1;q["mismatched_latest"]+=km!=kc
            q["changed_word"]+=classify(a)!=classify(b)
            q["opposite"]+=classify(a)*classify(b)<0
        t+=timedelta(days=1)
    return dict(pins=pins,cpi_manifest=PIN,editions=e,daily=q)
if __name__=="__main__":print(json.dumps(run(Path(".")),sort_keys=True,indent=2))
