from itertools import accumulate
from pathlib import Path
from collections import Counter
import csv,sys,json,hashlib
import numpy as np
x,p=map(Path,sys.argv[1:])
for f,h in [(x,'ecf2d49b2de59bf6fa53685f0501abda12d216f5821fc848b6519958e8628ee2'),(p,'2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383')]:
 assert hashlib.sha256(f.read_bytes()).hexdigest()==h
bank={}
for t,o,h,l,c,v,n in csv.reader(x.open()):
 t=int(t);assert t not in bank and t%3600==0 and t<1640995200
 bank[t]=(float(o),float(c))
T=np.load(p)['t'];assert (T<1640995200).all()
O=T-86400;assert (O%86400==0).all()
raw=bank;bank={t:np.log(raw[t+7200][1]/q[0]) for t,q in raw.items() if t%10800==0 and t+3600 in raw and t+7200 in raw}
train=[abs(v) for t,v in bank.items() if 1483228800<=t and t+10800<1577836800 and v]
med=np.median(train)
sign=lambda x:int(x>0)-int(x<0)
def close(w,rule):
 u=v=0
 for i,x in enumerate(accumulate(w),1):
  u+=x>0;v+=x<0
  if x!=0:continue
  if (u==v and u>0) if rule=='strict' else (u>0 and v>0) if rule=='two' else u+v>0:
   p=list(accumulate(w[:i]));return i,sign(sum(p)),sign(max(p)+min(p))
 return 0,0,0
out={}
for yr,a,b in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
 c=Counter();weeks=set();eventw=set()
 for origin in O[(O>=a)&(O<b)]:
  c['origins']+=1
  keys=list(range(origin-24*3600,origin-3*3600,3*3600));assert len(keys)==7 and keys[-1]+6*3600==origin
  if any(k not in bank for k in keys):continue
  c['covered']+=1
  w=[sign(bank[k])*(1+int(abs(bank[k])>med)) for k in keys]
  s,t,v=[close(w,k) for k in ('strict','two','simple')]
  for k,x in [('strict',s),('two',t),('simple',v)]:
   c[k]+=x[0]>0
  if s[0]:
   eventw.add(origin//604800)
   c['nonzero_area']+=s[1]!=0
   c['strict_inversion']+=s[1]*s[2]<0
   if s[1]!=s[2]:
    c['novel']+=1;weeks.add(origin//604800)
 c['novel_weeks']=len(weeks);c['event_weeks']=len(eventw)
 out[yr]=c
print(json.dumps(out))
