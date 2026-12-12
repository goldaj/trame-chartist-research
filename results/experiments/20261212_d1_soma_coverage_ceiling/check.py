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
origins={k:set() for k in ("fresh","maturity","rationed_maturity")}
allops=[]
for filename in sys.argv[1:]:
    fp=Path(filename); raw=fp.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==pins[fp.stem]
    ops=json.loads(raw)["seclending"]["operations"]
    counts=Counter(o["operationDate"] for o in ops if o["operationType"]=="Securities Lending")
    for o in ops:
        if o["operationType"]!="Securities Lending" or counts[o["operationDate"]]!=1 or o["auctionStatus"]!="Results":
            continue
        d,s,m=map(date.fromisoformat,(o["operationDate"],o["settlementDate"],o["maturityDate"]))
        u=datetime.fromisoformat(o["lastUpdated"])
        if o["releaseTime"]!="12:00" or o["closeTime"]!="12:15" or u.date()!=d or u.tzinfo or not time(12,15)<=u.time()<=time(14):
            continue
        assert d<date(2022,1,1) and d==s<m
        allops.append((at(d,14),at(m,0),o["totalParAmtSubmitted"]>o["totalParAmtAccepted"]))
assert len(sys.argv)==11 and {Path(f).stem for f in sys.argv[1:]} == pins.keys()
allops.sort()
assert len(allops)==47 and len({r for r,m,f in allops})==47
for i,(release,end,has_refused) in enumerate(allops):
    nxt=allops[i+1][0] if i+1<len(allops) else datetime.max.replace(tzinfo=UTC)
    for k in range(1,8):
        t=at(release.date()+timedelta(days=k),0,UTC)
        if t>=nxt:break
        stamp=int(t.timestamp())
        if t<release+timedelta(days=1):origins["fresh"].add(stamp)
        if t<end:
            origins["maturity"].add(stamp)
            if has_refused:origins["rationed_maturity"].add(stamp)
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_midnight_marker import check_midnight
import numpy as np
D=86400;H=3600
d,pin=tr.daily_record(Path("."),38)
t,y,p,q=[d[k] for k in ("t","y","prior","additive")];o=t-D
assert len(t)==1826 and pin=="d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b"
u,vv=read("H1",Path("input"),H);cx=dict(zip(u,vv[:,3]))
check_midnight(int(at(date(2021,11,7),0,UTC).timestamp()))
assert all(t0%D==0 and all(t0-j*H in cx for j in range(48)) and bool(z)==(cx[t0]>cx[t0-D]) for t0,z in zip(t,y))
base=q>p;y=y.astype(bool); assert t.max()<int(at(date(2022,1,1),0,UTC).timestamp())
ba=lambda z:float((z[y].mean()+(~z[~y]).mean())/2)
out={}
for name,days in origins.items():
    m=np.isin(o,list(days)); f=m&(base!=y)
    out[name]=dict(available=len(days),matched=int(m.sum()),fixed_pos=int((f&y).sum()),fixed_neg=int((f&~y).sum()),ceiling=ba(np.where(f,y,base)))
print(json.dumps(dict(base=ba(base),out=out),sort_keys=True))
