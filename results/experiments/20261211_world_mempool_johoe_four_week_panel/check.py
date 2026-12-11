import bisect,datetime,hashlib,json,re,sys,urllib.parse,urllib.request
from pathlib import Path
BASE='https://johoe.jochen-hoenicke.de/queue/2/db.php'
DATE='2019-01-03T00:00:00+00:00'
def acquire(path):
 t=int(datetime.datetime.fromisoformat(DATE).timestamp())
 url=BASE+'?'+urllib.parse.urlencode(dict(s=t,e=t+604800,i=10))
 with urllib.request.urlopen(url,timeout=12) as r:b=r.read(1500001);assert r.status==200 and len(b)<=1500000
 Path(path).write_bytes(b)
def audit(path):
 t=int(datetime.datetime.fromisoformat(DATE).timestamp())
 b=Path(path).read_bytes();m=re.fullmatch(r'call\((.*)\);?\s*',b.decode(),re.S);assert m
 q=json.loads(m[1]);ts=[p[0] for p in q];assert all(t<=p<t+604800 for p in ts)
 assert all(len(p)==4 and all(len(a)==58 for a in p[1:]) for p in q)
 assert all(x<y for x,y in zip(ts,ts[1:]))
 ages=[];current=[]
 for cut in range(t+3600,t+604801,3600):
  j=bisect.bisect_right(ts,cut-60)-1
  age=cut-ts[j] if j>=0 else None
  ages.append(age);current.append(q[j][2] if age is not None and age<=900 else None)
 valid_pairs=[(a,b) for a,b in zip(current,current[1:]) if a is not None and b is not None and sum(a)>0 and sum(b)>0]
 se=lambda x,k:sum(x[k:])/sum(x)
 diff=lambda a,b:(a>b)-(a<b)
 dirs=[(diff(sum(b),sum(a)),diff(se(b,28),se(a,28))) for a,b in valid_pairs]
 return dict(rows=len(ts),bytes=Path(path).stat().st_size,max_gap=max(y-x for x,y in zip(ts,ts[1:])),covered=sum(x is not None for x in current),max_age=max(x for x in ages if x is not None),valid_pairs=len(dirs),disagreements=sum(a*b==-1 for a,b in dirs),composition_moves_while_flat=sum(a==0 and b!=0 for a,b in dirs),sha256=hashlib.sha256(b).hexdigest())
WEEKS=['2017-04-03','2018-10-01','2019-01-03','2021-07-05']
folder=Path(sys.argv[1]);folder.mkdir(parents=True,exist_ok=True)
result={}
for week in WEEKS:
 DATE=week+'T00:00:00+00:00'
 p=folder/(week+'.jsonp')
 try:
  if len(sys.argv)>2 and not p.exists():acquire(p)
  result[week]=audit(p)
 except (TimeoutError,OSError) as exc:
  result[week]=dict(error=type(exc).__name__)
print(json.dumps(result,indent=2,sort_keys=True))
