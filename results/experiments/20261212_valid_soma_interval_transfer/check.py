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
pins.update({"2017-02-06":"449d1f2e0ea714e9d6ab44cacda9d81bbf6c0e4afa985a5a9a6e37cf19f62cd2","2018-02-05":"ba4b14443f1c141067cc78ea9e0917f916c0d84e42c6915769468d29f6017a89","2019-02-04":"98f4eed51f126bd6f1ddc3189680b92dce0e28a960c799c4d37820977752e023","2020-02-03":"09bead0e9b4a4165dd2b6841b9abd4bdbd98f177a39fa18d31b86e36b58650e0","2020-03-16":"bca674d332a525578a99ee6ed51f00f63d597664bf3aa29800b063976299eb65","2021-02-01":"0e8bd37564eb0b5115e6a7b7effc7f868f67b9f2a22fd1daed564aa48984fc98"})
from decimal import Decimal as DD
out=Counter()
columns=[Counter() for _ in range(3)]
comparisons=Counter()
days=set()
for filename in sys.argv[1:]:
    fp=Path(filename); raw=fp.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==pins[fp.stem]
    ops=json.loads(raw)["seclending"]["operations"]
    counts=Counter(o["operationDate"] for o in ops if o["operationType"]=="Securities Lending")
    for o in ops:
        if o["operationType"]!="Securities Lending" or counts[o["operationDate"]]!=1 or o["auctionStatus"]!="Results":
            continue
        d=date.fromisoformat(o["operationDate"]); u=datetime.fromisoformat(o["lastUpdated"])
        if o["releaseTime"]!="12:00" or o["closeTime"]!="12:15" or u.date()!=d or u.tzinfo or not time(12,15)<=u.time()<=time(14):
            continue
        assert d<date(2022,1,1) and d not in days
        days.add(d)
        ds=o["details"]; T=sum(r["parAmtSubmitted"]-r["parAmtAccepted"] for r in ds)
        if not T:
            out["no_ration"]+=1
            continue
        rows=[(DD(str(r["weightedAverageRate"]))*100,r["parAmtSubmitted"]-r["parAmtAccepted"])
              for r in ds if r["parAmtAccepted"]]
        unknown=sum(r["parAmtSubmitted"] for r in ds if not r["parAmtAccepted"])
        out["ration"]+=1; out["unknown_positive"]+=int(unknown>0)
        hi=max(x for x,_ in rows)
        states=[]
        for i,tol in enumerate(map(DD,("0","0.1","0.5"))):
            near=sum(q for r,q in rows if hi-r<=tol)
            assert 0<=near<=near+unknown<=T
            verdict="yes" if 2*near>=T else "no" if 2*(near+unknown)<T else "unknown"
            columns[i][verdict]+=1
            states.append(verdict)
        comparisons["zone01"]+=states[0]!=states[1]
        comparisons["zone05"]+=states[0]!=states[2]
assert len(sys.argv)==11 and {Path(f).stem for f in sys.argv[1:]} == pins.keys() and len(days)==47
print(json.dumps(dict(days=len(days),status=out,columns=columns,comparisons=comparisons),sort_keys=True))
