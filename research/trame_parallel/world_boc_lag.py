"""Audit clock sensitivity of a two-rate block; no BTC labels."""
from datetime import date,datetime,time,timedelta,timezone
from zoneinfo import ZoneInfo
from pathlib import Path
import bisect,hashlib,json,math,sys

PIN="78524a74e8a92c48a1512a563596fd4878dadbbc4ea36fb712d7cd3212ddfbcd"
TZ=ZoneInfo("America/Toronto")
def gate(d,delay):
    return int(datetime.combine(d+timedelta(days=delay),time(16,30),TZ).timestamp())
def encode(r):
    z=math.log(r)
    return 1 if z>.0005 else -1 if z<-.0005 else 0
def read(path):
    raw=Path(path).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==PIN
    result=[]
    prev=None
    for o in json.loads(raw)["observations"]:
        d=date.fromisoformat(o["d"])
        assert date(2017,5,1)<=d<=date(2021,12,31)
        u,c,e=(float(o[k]["v"]) for k in ("FXUSDCAD","FXCHFCAD","FXEURCAD"))
        v=(u/c,u/e)
        if prev is not None: result.append((d,tuple(encode(a/b) for a,b in zip(v,prev))))
        prev=v
    assert len(result)==1166 and all(a[0]<b[0] for a,b in zip(result,result[1:]))
    return result
def score(r,step):
    start=int(datetime(2017,5,1,tzinfo=timezone.utc).timestamp())
    end=int(datetime(2022,1,1,tzinfo=timezone.utc).timestamp())
    t0,t7=([gate(d,i) for d,_ in r] for i in (0,7))
    n=n0=n7=shared=identity=new7=0
    age=[]
    prev=-1
    for t in range(start,end,step):
        i=bisect.bisect_right(t0,t)-1
        j=bisect.bisect_right(t7,t)-1
        n+=1;n0+=i>=0;n7+=j>=0
        if j<0: continue
        assert t7[j]<=t and t0[j]<=t and i>=j
        if j!=prev:new7+=1
        prev=j
        shared+=1; identity+=r[i][1]==r[j][1];age.append((t-t0[j])/3600)
    return dict(n=n,nominal=n0,lagged=n7,shared=shared,identity=identity,
                distinct_lagged_releases=new7,age_median_hours=sorted(age)[len(age)//2])
def main(path):
    assert [(gate(date(2021,m,15),0)//3600)%24 for m in (1,7)]==[21,20]
    r=read(path)
    print(json.dumps({"input_sha256":PIN,"H1":score(r,3600),"D1":score(r,86400)},indent=2,sort_keys=True))
if __name__=="__main__":main(sys.argv[1])
