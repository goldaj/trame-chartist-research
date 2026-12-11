"""Join real M2 to the synchronized BTC/SP500/gold audit."""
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
def source(root):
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
    return mbook,cbook,pins
from research.trame_parallel.world_index_gold_joint_support import inputs,load,END
def run(path):
    m,c,pins=source(Path("."))
    g,_,_,_,_=load(Path("gold803/source"));g={t:x for t,x in g.items() if t<END}
    count=Counter();seen=set();changes=set();prev=None
    for a,b,_,_ in inputs(path):
        if not all(t in g for t in (a,b,a-3600,b-3600)):continue
        count["all_tri"]+=1
        t=datetime.fromtimestamp(b,timezone.utc)
        now={k for k in m.keys()&c.keys() if max(m[k][0],c[k][0])<=t}
        if not now:continue
        k=max(now);seen.add(k);gm,inf=m[k][1],c[k][1]
        count["both_editions_ready"]+=1
        stale=t-max(m[k][0],c[k][0])>timedelta(days=35)
        count["over_35_days"]+=stale
        count["real_vs_nominal_sign"]+=classify(gm)!=classify(real(gm,inf))
        if classify(gm)!=classify(real(gm,inf)):changes.add(k)
        older={j for j in c if c[j][0]<=t}
        if older:
            word=classify(real(gm,c[max(older)][1]))
            count["latest_CPI_different_month"]+=max(older)!=k
            count["latest_CPI_wrong_word"]+=word!=classify(real(gm,inf))
        prev=k
    return dict(counts=count,unique_matching_months=len(seen),unique_months_real_sign_diff=len(changes),source_pins=pins,fit=False,cpi_pin=PIN)
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
