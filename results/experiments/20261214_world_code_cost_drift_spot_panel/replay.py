import sys,json,hashlib,zipfile,io,csv
from pathlib import Path
import numpy as np
pins={}
def read(roots,slug,expected,extra=None):
 out={};files=sorted(f for root in roots for f in Path(root).glob(f'{slug}-1h-202[01]-??.zip'))
 if extra:files.append(Path(extra))
 assert len(files)==expected
 for f in files:
  h,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n==f.name and hashlib.sha256(f.read_bytes()).hexdigest()==h and n not in pins
  pins[n]=h
  with zipfile.ZipFile(f) as z:
   for row in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))):
    if row[0]=='open_time':continue
    k,cl=int(row[0]),int(row[6]); assert 1577836800000<=k<1640995200000 and cl<1640995200000 and k%3600000==0
    if cl-k!=3599999:continue
    assert k//1000 not in out
    out[k//1000]=float(np.log(float(row[4])/float(row[1])))
 return out
btc=read(sys.argv[2:3],'BTCUSDT',24);eth=read(sys.argv[3:5],'ETHUSDT',24,sys.argv[6]);peg=read(sys.argv[5:6],'USDCUSDT',24)


from collections import Counter,defaultdict
d=(-2,-1,2,1,0)
def tab(x):
 n=sum(x);mu=sum(q*p for q,p in zip(x,d))/n
 return dict(n=n,counts=x,mean=mu,var=sum(q*(p-mu)**2 for q,p in zip(x,d))/n,agree=(x[0]+x[1])/n,oppose=(x[2]+x[3])/n,neutral=x[4]/n,contributions=[q*p/n for q,p in zip(x,d)])
out={}
for name,a,b in [('BTC/ETH',btc,eth),('BTC/USDC',btc,peg),('ETH/USDC',eth,peg)]:
 count=defaultdict(Counter)
 for t in sorted(a.keys()&b.keys()):
  A=int(np.sign(a[t]));B=int(np.sign(b[t]));mo=str(np.datetime64(t,'s').astype('datetime64[M]'))
  k={(1,1):0,(-1,-1):1,(1,-1):2,(-1,1):3}.get((A,B),4)
  count[mo][k]+=1
 def seq(v):return [v[i] for i in range(5)]
 months={m:tab(seq(values)) for m,values in count.items()}
 summaries={}
 for y in ['2020','2021']:
  for s in ['H1','H2','']:
   v=sum([z for m,z in count.items() if m[:4]==y and (not s or (int(m[5:7])<=6)==(s=='H1'))],Counter())
   summaries[y+s]=tab(seq(v))
 out[name]=dict(months=months,summaries=summaries)
print(json.dumps(dict(metrics=out,pins=pins)))
