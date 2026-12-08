"""D1-496: parse two explicitly published changes without touching the market tape."""
from calendar import month_name
from collections import Counter
from datetime import datetime,timedelta
from hashlib import sha256
import html,json,re
from pathlib import Path
from zoneinfo import ZoneInfo
from research.s3r_exotic.workprint_source import ARCHIVE,DATES_PIN,EMBARGO,PREFIX
PROTOCOL="bad6a20124a3d9bb5d150539a5d64c3213f8f7cf"
M="|".join(month_name[1:])
N=r"[+−-]?[0-9][0-9,]*"
REL=re.compile(rf"\bfor ({M}) (?:was |is )?revised (up|down)(?: by ({N}),?)? from ({N}) to ({N})",re.I)
START=re.compile(r"the change in total nonfarm payroll employment for",re.I)
def number(v):return int(v.replace(",","").replace("−","-"))
def extract(s,day):
    q=EMBARGO.search(s)
    if not q or datetime.strptime(q[3],"%B %d, %Y").date()!=day:return None,"embargo"
    loc=datetime.fromisoformat(day.isoformat()+"T"+q[1].zfill(5)).replace(tzinfo=ZoneInfo("America/New_York"))
    if q[2] not in ("ET",loc.tzname()):return None,"timezone"
    if re.search(r"reissu(?:ed|ance)|correct(?:s|ing|ed|ion)\b",s[q.end():q.end()+600],re.I):
        return None,"correction flag"
    a=START.search(s,q.end())
    if not a:return None,"revision paragraph not matched"
    z=s[a.start():a.start()+650].split(".")[0]
    matches=REL.findall(z)
    if len(matches)!=2:return None,"two explicit revisions not matched"
    changes={}
    for month,d,k,v,w in matches:
        i=list(month_name).index(month.capitalize());delta=number(w)-number(v)
        if not (delta>0 if d.lower()=="up" else delta<0):return None,"sign mismatch"
        if k and abs(delta)!=number(k):return None,"printed magnitude mismatch"
        changes[i]=delta
    months=[(day.month-1-v)%12+1 for v in (3,2)]
    if set(months)!=changes.keys():return None,"month mismatch"
    return [changes[v] for v in months],None
def check():
    day=datetime.fromisoformat("2021-09-03").date()
    s="Embargoed until 8:30 a.m. (ET) Friday, September 3, 2021. The change in total nonfarm payroll employment for June was revised up by 24,000, from +938,000 to +962,000, and the change for July was revised down from +943,000 to +919,000."
    assert extract(s,day)==([24000,-24000],None)
    assert extract(s.replace("24,000","25,000"),day)[1]=="printed magnitude mismatch"
def run(folder,out):
    check();d=(folder/"empsit-dates-2017-2021.json").read_bytes()
    assert sha256(d).hexdigest()==DATES_PIN
    audit=[];n=Counter();private=[]
    for stamp in json.loads(d):
        day=datetime.fromisoformat(stamp).date()
        assert 2017<=day.year<=2021
        name="empsit_"+day.strftime("%m%d%Y")+".htm"
        raw=(folder/(name+".prefix")).read_bytes();assert 0<len(raw)<=PREFIX
        s=" ".join(html.unescape(re.sub(r"<[^>]+>"," ",raw.decode("utf-8","replace"))).split())
        a,reason=extract(s,day)
        row=dict(edition=stamp,source=ARCHIVE+name,sha256=sha256(raw).hexdigest(),bytes=len(raw))
        if a is None:
            row["unmatched"]=reason;n[reason]+=1
        else:
            assert len(a)==2
            x,y=a
            row["candidate_d1_gate"]=(day+timedelta(days=2)).isoformat()+"T00:00:00Z"
            n["qualified"]+=1
            n["opposite"]+=int(x*y<0)
            n["low_net_opposite"]+=int(x*y<0 and 4*abs(x+y)<=abs(x)+abs(y))
            private.append(dict(day=stamp,gate=row["candidate_d1_gate"],deltas=a))
        audit.append(row)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      date_index_sha256=DATES_PIN,editions=len(audit),counts=n,publication_proven=False,trained=False,audit=audit)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    (out/"private_editions.json").write_text(json.dumps(private,sort_keys=True)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]),Path(sys.argv[2]))
