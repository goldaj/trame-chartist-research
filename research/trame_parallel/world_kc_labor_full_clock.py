"""Check timing, not market outcomes, for the enumerated KC Fed LMCI archive."""
from datetime import datetime, date, time, timedelta, timezone
from math import isfinite
from hashlib import sha256
from pathlib import Path
from bisect import bisect_right
from zoneinfo import ZoneInfo
import json
UTC=timezone.utc
CHICAGO=ZoneInfo("America/Chicago")
BASE=Path("experiments-local")
def load():
    paths=[BASE/"world_kc_labor_2014_headers"/"v2b.json"]
    for y in range(2015,2022):
        for q in range(1,5):
            n="v2b" if (y,q)==(2017,2) else ("c" if (y,q)==(2021,4) else "b")
            paths.append(BASE/f"world_kc_labor_{y}_q{q}_vintages"/f"{n}.json")
    out=[]; hashes={}
    for path in paths:
        raw=path.read_bytes(); hashes[str(path)]=sha256(raw).hexdigest()
        for x in json.loads(raw):
            assert not x.get("failed"),(path,x)
            d=date.fromisoformat(x.get("release",x.get("date")))
            obs=date.fromisoformat(x.get("latest_observation",x.get("latest"))+"-01")
            level=x.get("level",x.get("activity"));moment=x["momentum"]
            assert isfinite(level) and isfinite(moment)
            assert obs<d
            gate=datetime.combine(d+timedelta(days=1),time(),CHICAGO).astimezone(UTC)
            monthend=(obs.replace(day=28)+timedelta(days=4)).replace(day=1)
            naive=datetime.combine(monthend,time(),UTC)
            out.append((d,gate,naive,level,moment))
    return sorted(out),hashes
def panel(editions,start,stop,step):
    k=[x[1] for x in editions]; n=[x[2] for x in editions]
    no=stale=naive=common=sign=late_diff=0;used=set();o=start
    while o<stop:
        i=bisect_right(k,o)-1; j=bisect_right(n,o)-1; late=bisect_right(k,o-timedelta(days=1))-1
        if i<0: no+=1
        elif (o-k[i])>=timedelta(days=45):stale+=1
        else:
            assert k[i]<=o;used.add(i)
            common+=j>=0
            naive+=j>i
            if j>=0:sign+=((editions[i][3]>0,editions[i][4]>0)!=(editions[j][3]>0,editions[j][4]>0))
            late_diff+=late!=i
        o+=step
    return dict(n=int((stop-start)/step),covered=len(range(0,int((stop-start)/step)))-no-stale,no_initial=no,stale=stale,distinct_editions=len(used),naive_ahead=naive,naive_common=common,naive_sign_diff=sign,extra_day_changes=late_diff)
def main():
    a,h=load()
    assert len(a)==89 and len(set(x[0] for x in a))==89
    assert all(x[2]<x[1] for x in a) and all(x[2]<y[2] for x,y in zip(a,a[1:]))
    m=lambda y:datetime(y,1,1,tzinfo=UTC)
    out={}
    for name,start,end in (("train_available_span",2014,2017),("monitor",2017,2022)):
       out[name]={k:panel(a,m(start),m(end),timedelta(hours=d)) for k,d in (("H1",1),("D1",24))}
    print(json.dumps(dict(bounds=[a[0][0].isoformat(),a[-1][0].isoformat()],gates={str(i):sum(x[1].hour==i for x in a) for i in [5,6]},gap_days=max((y[1]-x[1]).total_seconds()/86400 for x,y in zip(a,a[1:])),coverage=out,input_hashes=h),indent=2,sort_keys=True))
if __name__=="__main__":main()
