from pathlib import Path
from datetime import datetime,date,time,timedelta
from zoneinfo import ZoneInfo
from collections import Counter
import hashlib,json,sys
ET=ZoneInfo("America/New_York"); UTC=ZoneInfo("UTC")
pins = {
"2021-06-01":"66774be87c00996f06c69cfb1a5a09aac236961e53bf401bb70492afc3e6344e",
"2021-10-04":"467bdf9064118b67bc4e589f0f23e1e3f4d30914eac0268203b3a8424acc32bb",
"2021-11-01":"9ebf21358181cb2503ed55fc2a7b5d4c0c8c00d924be9cc64c91e6674f31f890",
"2021-11-08":"1ddf317c4fd1c37e294a5e58986840b574d7b9544e3896c3b795a6f594b17146",
}
def at(day,h,tz=ET):return datetime.combine(day, time(h), tz).astimezone(UTC)
origins=set()
for filename in sys.argv[1:]:
    fp=Path(filename); raw=fp.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==pins[fp.stem]
    ops=json.loads(raw)["seclending"]["operations"]
    counts=Counter(o["operationDate"] for o in ops if o["operationType"]=="Securities Lending")
    eligible=[]
    for o in ops:
        if o["operationType"]!="Securities Lending" or counts[o["operationDate"]]!=1 or o["auctionStatus"]!="Results":
            continue
        d,s,m=map(date.fromisoformat,(o["operationDate"],o["settlementDate"],o["maturityDate"]))
        u=datetime.fromisoformat(o["lastUpdated"])
        if o["releaseTime"]!="12:00" or o["closeTime"]!="12:15" or u.date()!=d or u.tzinfo or not time(12,15)<=u.time()<=time(14):
            continue
        assert d<date(2022,1,1) and d==s<m
        eligible.append((at(d,14),at(m,0),(m-s).days))
    eligible.sort()
    duration=Counter(); outcomes=Counter()
    for i,(release,end,lag) in enumerate(eligible):
        duration[lag]+=1
        next_release = eligible[i+1][0] if i+1<len(eligible) else datetime.max.replace(tzinfo=UTC)
        dates = [at(release.date()+timedelta(days=k),0,UTC) for k in range(1,8)]
        kept={t for t in dates if release < t < min(end,next_release)}
        fresh={t for t in dates if release < t < min(release+timedelta(days=1),next_release)}
        assert not origins.intersection(kept)
        origins.update(kept)
        outcomes.update(dict(common=len(kept&fresh),maturity_only=len(kept-fresh),fresh_only=len(fresh-kept)))
    print(fp.stem,dict(duration),dict(outcomes))
assert len(sys.argv)==5 and {Path(f).stem for f in sys.argv[1:]} == pins.keys()
