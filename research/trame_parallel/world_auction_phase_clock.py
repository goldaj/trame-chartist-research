"""WORLD: check feasible currency-market joins on calendar only."""
from bisect import bisect_right
from datetime import datetime,date,timedelta,time,timezone
from zoneinfo import ZoneInfo
from collections import defaultdict
from pathlib import Path
import json
from hashlib import sha256
SOURCES=("experiments-local/world_auction_ladder_2015_16/sources/body.json","daily379/private/body.json")
PINS=("e8961b94a0275c57badef698bac423fee0b4292e5e0b0bd35e8999e89b072d7a","dd715a09308a28b7414eb2cf8203a33b94009e8adab8560cce29d1299baeaed7")
NY=ZoneInfo("America/New_York")
def main():
    grouped=defaultdict(list)
    for path,pin in zip(SOURCES,PINS):
        raw=Path(path).read_bytes();assert sha256(raw).hexdigest()==pin
        for x in json.loads(raw)["data"]:grouped[x["original_security_term"]].append((date.fromisoformat(x["auction_date"]),x["reopening"]))
    def date0(d):return datetime.combine(d,time(),NY).astimezone(timezone.utc)
    def gate(d,delay):return datetime.combine(d+timedelta(days=delay),time(23,59),NY).astimezone(timezone.utc)
    states={}
    for k,data in grouped.items():
        data.sort();z=[]
        for i,(d,r) in enumerate(data):
            ok=any(2<=(d-x).days<=100 and p==r for x,p in data[:i])
            z.append((date0(d),gate(d,2),gate(d,3),ok))
        states[k]=z
    start=datetime(2015,1,1,tzinfo=timezone.utc);cut=datetime(2017,1,1,tzinfo=timezone.utc);end=datetime(2022,1,1,tzinfo=timezone.utc)
    out={}
    for tenor,z in states.items():
        clocks=[[r[i] for r in z] for i in [1,2]]
        row={}
        for label,s,e in [("train",start,cut),("monitor",cut,end)]:
            now=s;active=delayed=common=diff=0;ed=set();n=0
            while now<e:
                a,b=(bisect_right(c,now)-1 for c in clocks)
                k,l=[i>=0 and z[i][3] and now-z[i][0]<=timedelta(days=35) for i in (a,b)]
                active+=k;delayed+=l
                if k and l:
                    common+=1;diff+=a!=b;ed.add(a)
                n+=1;now+=timedelta(days=1)
            row[label]=dict(n=n,primary=active,delayed=delayed,common=common,different_source=diff,primary_sessions_on_common=len(ed))
        out[tenor]=row
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":main()
