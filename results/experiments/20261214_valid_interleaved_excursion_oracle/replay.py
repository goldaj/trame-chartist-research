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
from collections import Counter
import datetime
btc=read(sys.argv[1:2],'BTCUSDT',24);eth=read(sys.argv[2:4],'ETHUSDT',24,sys.argv[4])

ev={};prev=None;x=[0,0];s=[None,None]
for t in sorted(btc.keys()&eth.keys()):
 if prev is None or t-prev!=3600 or t==1609459200:x=[0,0];s=[None,None]
 v=[int(np.sign(btc[t])),int(np.sign(eth[t]))];n=[a+b for a,b in zip(x,v)];m=0
 for j in [0,1]:
  k=1-j
  if x[j] and not n[j]:
   m|=1
   if s[k] is not None and s[k]<s[j] and n[k]!=0:
    m|=2
    if t-s[j]<=10800:m|=4
 for j in [0,1]:
  if x[j]==0 and n[j]:s[j]=t
  if n[j]==0:s[j]=None
 ev[t]=m;x=n;prev=t
opts=[('H+1',sys.argv[5],3600,'cut','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'),('J+1',sys.argv[6],86400,'additive','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383')]
out={}
for name,f,hor,k,sha in opts:
 assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
 z=np.load(f);t=z['t'];assert (t<1640995200).all() and (np.diff(t)>0).all()
 o=t-hor;b=z[k]>z['prior'];y=z['y'].astype(bool);complete=np.zeros(len(t),bool);act=np.zeros(len(t),int)
 for j,ot in enumerate(o):
  tm=range(int(ot)-3600-hor,int(ot)-3600,3600)
  if any(k not in ev for k in tm):continue
  complete[j]=True
  for k0 in tm:act[j]|=ev[k0]
 months=o.astype('datetime64[s]').astype('datetime64[M]')
 for yr,lo,hi in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
  u=(o>=lo)&(o<hi);bad=(b!=y)&u;class_n=np.array([sum(u&~y),sum(u&y)])
  def impact(m):
   return 50*(sum(m&bad&~y)/class_n[0]+sum(m&bad&y)/class_n[1])
  base=100-impact(u);masks=[u&((act&k)!=0) for k in [1,2,4]]
  rows={}
  for a,m in zip(['closure','nested','nested_3h'],masks):
   rows[a]=dict(n=int(sum(m)),class_n=[int(sum(m&~y)),int(sum(m&y))],errors=[int(sum(m&bad&~y)),int(sum(m&bad&y))],ceiling=base+impact(m))
  rng=np.random.default_rng(42+yr+hor);bounds=[]
  for j in range(256):
   pick=np.zeros(len(t),bool)
   for mt in np.unique(months[u]):
    for label in [False,True]:
     g=(months==mt)&(b==label)
     idx=np.flatnonzero(g&masks[0]); n=int(sum(g&masks[1]));assert n<=len(idx)
     pick[rng.choice(idx,n,replace=False)]=True
   assert int(sum(pick))==rows['nested']['n']
   bounds.append(base+impact(pick))
  out[f'{name}/{yr}']=dict(base=base,n=int(sum(u)),complete=int(sum(complete&u)),masks=rows,witness=np.quantile(bounds,[.05,.5,.95]).tolist())
print(json.dumps(dict(metrics=out,pins=pins)))

