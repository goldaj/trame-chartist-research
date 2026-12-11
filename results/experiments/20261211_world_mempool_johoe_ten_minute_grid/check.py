import datetime,hashlib,json,re,urllib.parse,urllib.request
BASE='https://johoe.jochen-hoenicke.de/queue/2/db.php'
DATES=['2017-01-03T00:00:00+00:00','2019-01-03T00:00:00+00:00','2021-01-03T00:00:00+00:00']
def query(d):
 t=int(datetime.datetime.fromisoformat(d).timestamp())
 url=BASE+'?'+urllib.parse.urlencode(dict(s=t,e=t+21600,i=10))
 with urllib.request.urlopen(url,timeout=10) as r:b=r.read(150001);assert r.status==200
 m=re.fullmatch(r'call\((.*)\);?\s*',b.decode(),re.S);assert m
 q=json.loads(m[1]);ts=[p[0] for p in q];assert all(t<=p<t+21600 for p in ts)
 assert all(len(p)==4 and all(len(a)==58 for a in p[1:]) for p in q)
 ages=[min((cut-s for s in ts if s<=cut-60),default=100000) for cut in range(t+3600,t+21601,3600)]
 return dict(date=d,rows=len(ts),hour_max=max(ages),age_count={str(l):sum(a<=l for a in ages) for l in [120,360,900,3600]},sha256=hashlib.sha256(b).hexdigest())
print(json.dumps([query(d) for d in DATES],indent=2))
