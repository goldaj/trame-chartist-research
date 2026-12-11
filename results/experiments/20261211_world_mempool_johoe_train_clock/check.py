import datetime, hashlib, json, re, sys, urllib.parse, urllib.request
from urllib.error import URLError
BASE='https://johoe.jochen-hoenicke.de/queue/2/db.php'
DATES=['2016-12-15T12:00:00+00:00','2016-12-16T12:00:00+00:00','2016-12-20T12:00:00+00:00','2016-12-30T12:00:00+00:00','2017-01-03T12:00:00+00:00']
def query(d):
 t=int(datetime.datetime.fromisoformat(d).timestamp())
 url=BASE+'?'+urllib.parse.urlencode(dict(s=t,e=t+300,i=1))
 try:
  with urllib.request.urlopen(url,timeout=8) as r:b=r.read(100001);status=r.status
 except (TimeoutError,URLError) as e:
  return dict(date=d,success=False,error=type(e).__name__)
 m=re.fullmatch(r'call\((.*)\);?\s*',b.decode(),re.S)
 if status!=200 or not m:return dict(date=d,success=False,status=status,response_size=len(b))
 q=json.loads(m[1]);ts=[p[0] for p in q]
 assert all(t<=p<t+300 for p in ts)
 return dict(date=d,success=True,status=status,n=len(ts),offsets=[p-t for p in ts],sha256=hashlib.sha256(b).hexdigest())
print(json.dumps([query(d) for d in DATES],indent=2))
