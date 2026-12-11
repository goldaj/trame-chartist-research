from urllib.request import Request,urlopen
import json,sys,hashlib
from pathlib import Path
from datetime import datetime,timezone
from bisect import bisect_left
import numpy as np
SHA="40ace77e263699f096531e25f5dac59f6449764bd0683adf03c0772423fd3034"
url="https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?period1=1483228800&period2=1640995200&interval=1d"
if len(sys.argv)>1:raw=Path(sys.argv[1]).read_bytes()
else:
 with urlopen(Request(url,headers={"Accept":"application/json","User-Agent":"TRAME research data check"}),timeout=10) as r:
  raw=r.read(1000001);assert r.geturl()==url and len(raw)<=1000000
assert hashlib.sha256(raw).hexdigest()==SHA
q=json.loads(raw)["chart"]["result"][0]
t=q["timestamp"];p=q["indicators"]["quote"][0]["close"];op=q["indicators"]["quote"][0]["open"]
assert len(t)==len(p)==1259 and max(t)<1640995200
D=86400
available=[(x//D+1)*D+21600 for x in t]
def ema(x):
 a,b=x[0],x[0];o=[]
 for v in x:
  a+=2/51*(v-a);b+=2/201*(v-b);o.append(a>b)
 return o
def vote(xs,es,k):
 b=es[k];r=np.diff(np.log(xs[k-8:k+1]))
 last=np.sign(r[-1]);s6=np.sign(r[-6:].sum());s2=np.sign(r[-2:].sum())
 a=s6 if s6*s2>0 else (s2 if s6*s2<0 and abs(r[-2:].sum())>=.5*abs(r[-6:]).sum() else last)
 return bool(a>0) if a else b,bool(last>0) if last else b
rows=[];e=ema(p);ties=0;gap=0;first=set();events=0
for j,o in enumerate(t[:-1]):
 i=bisect_left(available,o)-1
 if i<200:continue
 if t[j+1]//D-o//D>4:gap+=1;continue
 assert i<j and available[i]<o<=available[i+1]
 if p[j]==p[j+1]:ties+=1;continue
 g,ps=vote(p,e,i);gl,_=vote(p,e,i-1)
 y=p[j+1]>p[j]
 month=datetime.fromtimestamp(o,timezone.utc).strftime("%Y-%m")
 yr=month[:4]
 if yr not in first:
  assert (g,ps)==vote(p[:i+1],ema(p[:i+1]),i)
  first.add(yr)
 a,b=op[i]-p[i-1],p[i]-p[i-1]
 event=a*b<0;events+=int(event)
 rows.append((month,y,g,gl,e[i],ps,not ps,b>0 if event else g))
m=np.array([r[0] for r in rows]);y,*vs=map(np.asarray,zip(*(r[1:] for r in rows)))
arms=dict(zip(("grammar","grammar_delayed","ema","persistence","anti_persistence","bridge_fill"),vs))
def ba(a,y):return float(.5*(a[y].mean()+(~a[~y]).mean()))
report={}
for k in ["all",*sorted(first)]:
 z=np.ones(len(y),bool) if k=="all" else np.char.startswith(m,k)
 report[k]=dict(n=int(z.sum()),scores={k:ba(a[z],y[z]) for k,a in arms.items()})
months=np.unique(m);rng=np.random.default_rng(20261211)
def counts(a):
 return np.array([[(a&(m==k)&y).sum(),((~a)&(m==k)&(~y)).sum(),((m==k)&y).sum(),((m==k)&(~y)).sum()] for k in months])
samples=rng.integers(len(months),size=(2000,len(months)))
def resample(a):
 b=counts(a)[samples].sum(1)
 return .5*(b[:,0]/b[:,2]+b[:,1]/b[:,3])
ref=resample(arms["grammar"])
ci={k:np.quantile(ref-resample(v),[.025,.975]).tolist() for k,v in arms.items() if k!="grammar"}
print(json.dumps(dict(sha256=SHA,cohorts=report,ci_grammar_minus=ci,ties=ties,gaps_gt_four_days=gap,monthly_blocks=len(months),bridge_events=events,bridge_changes=int(np.sum(arms['grammar']!=arms['bridge_fill']))),indent=2))