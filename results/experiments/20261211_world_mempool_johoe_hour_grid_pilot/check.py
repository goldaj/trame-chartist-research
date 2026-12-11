import datetime,hashlib,json,re,sys,urllib.parse,urllib.request
from urllib.error import URLError
BASE='https://johoe.jochen-hoenicke.de/queue/2/db.php'
DATES=['2017-01-03T00:00:00+00:00','2019-01-03T00:00:00+00:00','2021-01-03T00:00:00+00:00']
def query(d):
 t=int(datetime.datetime.fromisoformat(d).timestamp())
 url=BASE+'?'+urllib.parse.urlencode(dict(s=t,e=t+86400,i=60))
 try:
  with urllib.request.urlopen(url,timeout=10) as r:b=r.read(150001);status=r.status
 except (TimeoutError,URLError) as e:
  return dict(date=d,success=False,error=type(e).__name__)
 m=re.fullmatch(r'call\((.*)\);?\s*',b.decode(),re.S)
 if status!=200 or not m:return dict(date=d,success=False,status=status,response_size=len(b))
 q=json.loads(m[1]);ts=[p[0] for p in q];assert all(t<=p<t+86400 for p in ts)
 assert all(len(p)==4 and all(len(a)==58 for a in p[1:]) for p in q)
 ages=[min((cut-s for s in ts if s<=cut-60),default=100000) for cut in range(t+3600,t+86401,3600)]
 return dict(date=d,success=True,rows=len(ts),hour_max=max(ages),age_count={str(l):sum(a<=l for a in ages) for l in [120,900,3600,7200]},sha256=hashlib.sha256(b).hexdigest())
print(json.dumps([query(d) for d in DATES],indent=2))
