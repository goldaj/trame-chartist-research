import datetime, hashlib, json, re, sys
from pathlib import Path
DATES=["2017-12-18T12:00:00+00:00","2021-11-10T12:00:00+00:00"]
def extract(path,date):
 start=int(datetime.datetime.fromisoformat(date).timestamp())
 b=Path(path).read_bytes()
 m=re.fullmatch(r'call\((.*)\);?\s*',b.decode(),re.S)
 assert m is not None
 data=json.loads(m[1])
 assert all(len(row)==4 for row in data)
 ts=[p[0] for p in data];set_minutes={int((t-start)//60) for t in ts}
 assert all(start<=t<start+300 for t in ts) and all(t<u for t,u in zip(ts,ts[1:]))
 lens={len(z) for _,*arrays in data for z in arrays}
 assert all(isinstance(v,int) and v>=0 for _,*arrays in data for a in arrays for v in a)
 return dict(date=date,count=len(ts),occupied_minutes=len(set_minutes),biggest_internal_gap=max((u-t for t,u in zip(ts,ts[1:])),default=None),offsets=[t-start for t in ts],distinct_array_lengths=sorted(lens),sha256=hashlib.sha256(b).hexdigest())
print(json.dumps([extract(p,d) for p,d in zip(sys.argv[1:],DATES,strict=True)],indent=2))
