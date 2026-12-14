import sys,gzip,csv,datetime as dt,json,hashlib
from pathlib import Path
from decimal import Decimal
import numpy as np
PINS={"ethusd-2018.json":"2aa1f38e2566710a5e97f59df331fd7b1f00d55f59c422cc933b274abe3261e4","ethusd-2019.json":"f4ada6dd9ca7b847d8b04ce91bb732572aef10b8bd14974fd3264ca7622488f2","ethbtc-ohlc-2018.json":"7c12a0cdb2455d8168cfa8f5544184b4fe3d09af573877a978c94fec3a4781a5","ethbtc-ohlc-2019.json":"6e392075683f2a11ccec009f9cf3c7a823dbb30927ed24dc75e11b8f25f9b01a","BTCUSD_bitstamp_1min_2018.csv.gz":"5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822","BTCUSD_bitstamp_1min_2019.csv.gz":"0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c"}
def check(f):
 h=hashlib.sha256(f.read_bytes()).hexdigest()
 assert h==PINS[f.name]
PINS.update({"ethusd-2020.json":"08e90be96bc438f634979f93f6276078189d080108ab60b11a75519d65cb7014","ethusd-2021.json":"7fd57a7236dda65f3d269c718cccd1158f97e48cf2b05efa5468e3c4aa77460c","ethbtc-ohlc-2020.json":"19e6281284fb3ed6473440e18a028c181f3fde741e86b1ab7f6c9be39ba31082","ethbtc-ohlc-2021.json":"800e6bde1192e037401775cfdc09b8d24a7a561670fcbdc6cfbab9c9c2642a79","BTCUSD_bitstamp_1min_2020.csv.gz":"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532","BTCUSD_bitstamp_1min_2021.csv.gz":"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"})


PINS['BTCUSD_bitstamp_1min_2017.csv.gz']='4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e'
ep=Path(sys.argv[1]);assert hashlib.sha256(ep.read_bytes()).hexdigest()=="ab55abf2dda752d2f94943d5ed4aa1c329cf87247e53770176f80d5bf932b734"
eth={}
for line in ep.read_text().splitlines():
 q=line.split(',');t0=int(q[0]);assert t0<1640995200 and t0%3600==0
 if t0<1483228800:continue
 eth[t0]=float(np.log(float(q[4])/float(q[1])))
btc={}
for yy in range(2017,2022):
 ff=Path(sys.argv[2])/f"BTCUSD_bitstamp_1min_{yy}.csv.gz";check(ff)
 prev=None;gg={}
 with gzip.open(ff,'rt') as h:
  head0=h.readline();assert head0.startswith('datetime_utc,open,')
  for l in h:
   t0,o,hi,lo,c,v=l.strip().split(',')
   d=dt.datetime.fromisoformat(t0);assert d.utcoffset()==dt.timedelta(0) and d.second==0 and d.year==yy
   tm=int(d.timestamp());assert prev is None or prev<tm;prev=tm
   k=tm-tm%3600;o=float(o);c=float(c)
   assert 0<float(lo)<=min(o,c)<=max(o,c)<=float(hi)
   if k not in gg:gg[k]=[o,c,1]
   else:gg[k][1]=c;gg[k][2]+=1
 for k,(o,c,n) in gg.items():
  if n==60:btc[k]=float(np.log(c/o))
from scipy.special import expit,logit
from scipy.optimize import minimize
f=Path(sys.argv[3]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (np.diff(t)>0).all()
O=t-86400;y=z['y'].astype(bool);p=z['additive'];prior=z['prior'];b=p>prior


kfile=Path(sys.argv[4]);PINS['XBTUSD_60']='ecf2d49b2de59bf6fa53685f0501abda12d216f5821fc848b6519958e8628ee2'
assert hashlib.sha256(kfile.read_bytes()).hexdigest()==PINS['XBTUSD_60']
kbtc={}
for line in kfile.read_text().splitlines():
 q=line.split(',');t0=int(q[0]);assert t0%3600==0 and t0<1640995200
 if t0<1483228800:continue
 kbtc[t0]=float(np.log(float(q[4])/float(q[1])))

X=[[],[]];I=[]
for j,o in enumerate(O):
 ts=range(int(o)-25*3600,int(o)-3600,3600)
 if any(k not in eth or k not in btc or k not in kbtc for k in ts):continue
 I.append(j)
 for k,B in enumerate([btc,kbtc]):
  X[k].append(np.sign([[B[k0],eth[k0]] for k0 in ts]).astype(int)+1)
I=np.array(I);month=O.astype('datetime64[s]').astype('datetime64[M]')
out=dict(train={},test={},pins=PINS)
def score(k,Q):
 m=(O>=k)&(O<k+370*86400)
 if k==1577836800:m=(O>=k)&(O<1609459200)
 if k==1609459200:m=(O>=k)&(O<1640995200)
 N=np.array([np.sum(m&(y==c)) for c in [0,1]])
 D=(Q!=b)&m;Re=D&(Q==y);Ha=D&(Q!=y)
 bat=lambda q:float(np.mean([np.sum(m&(q==y)&(y==j))/N[j] for j in [0,1]]))
 T=np.array([[np.sum(w&(Q==y)&(y==j)) for j in [0,1]]+[np.sum(w&(y==j)) for j in [0,1]] for mm in np.unique(month[m]) for w in [m&(month==mm)]])
 u=T[np.random.default_rng(42).integers(0,len(T),(4096,len(T)))].sum(1)
 return dict(n=int(m.sum()),base=bat(b),ba=bat(Q),switches=int(D.sum()),repairs=int(Re.sum()),harms=int(Ha.sum()),absolute_q05=float(np.quantile(np.mean(u[:,:2]/u[:,2:],axis=1),.05)))
pp=np.arange(0,24,2);ii=np.arange(1,24,2)
zk={}
for label,lo,hi in [('long',1483228800,1577836800),('near',1577836800,1609459200)]:
 tr=(t[I]<hi)&(O[I]>=lo);mon=O[I]>=hi
 out['train'][label]=int(tr.sum());d=I[mon]
 for name,T in zip(['BIT','KRA'],X):
  T=np.array(T);Z=T[tr];V=T[mon];Y=y[I[tr]];votes=[]
  for g in [[(pp,pp),(ii,ii)],[(pp,ii),(ii,pp)]]:
   v=[]
   for j in range(2):
    k0=np.zeros(len(d))
    for a,c in g:
     h0=np.bincount(Z[~Y][:,a,j].ravel(),minlength=3)+1
     h1=np.bincount(Z[Y][:,a,j].ravel(),minlength=3)+1
     k0+=np.log(h1/h1.sum())[V[:,c,j]].sum(1)-np.log(h0/h0.sum())[V[:,c,j]].sum(1)
    v.append(np.sign(np.round(k0,12)))
   a0,b0=v;q=b.copy();q[d]=np.where(a0*b0>0,a0>0,b[d]);votes.append(q)
  z=b.copy();s=(votes[0]==votes[1])&(votes[0]!=b);z[s]=votes[0][s]
  zk[label,name]=z.copy()
  for k,y0 in [(1577836800,2020),(1609459200,2021)]:
   if k<hi:continue
   g=(O>=k)&(O<(1609459200 if y0==2020 else 1640995200))
   d0={n:score(k,q) for n,q in zip(['normal','crossed','consensus'],[*votes,z])}
   d0.update(covered=int(np.sum(g[I])),disagree=int(np.sum(g&(votes[0]!=votes[1]))))
   out['test'][f'{label}/{name}/{y0}']=d0



M=(O>=1609459200)&(O<1640995200)
from itertools import combinations
arms=list(zk)
m=M & np.isin(np.arange(len(O)),I)
x=np.stack([m & (zk[a]!=b) for a in arms])
e=m & (b!=y)
w=np.where(y,.5/sum(m&y),.5/sum(m&~y))
g=[np.flatnonzero((month==mm)&(b==cl)&m) for mm in np.unique(month[m]) for cl in (False,True)]
score0=lambda z: 100*float(w[z].sum())
base=score0(m&~e)
log={'n':int(sum(m)),'base':base,'arms':['/'.join(a) for a in arms],'coalitions':{}}
for k in range(1,len(arms)+1):
 for ids in combinations(range(len(arms)),k):
  r=e&x[list(ids)].any(axis=0)
  log['coalitions'][','.join(str(i) for i in ids)]=[int(r.sum()),base+score0(r)]
real=e&x.any(axis=0)
log['exclusive']=[int(sum(real&x[j]&(x.sum(axis=0)==1))) for j in range(len(arms))]
log['marginal_points']=[score0(real&x[j]&(x.sum(axis=0)==1)) for j in range(len(arms))]
rng=np.random.default_rng(16); sims=[]; schedule=x.any(axis=0)
for _ in range(512):
 a=np.zeros(len(O),bool)
 for ix in g:a[ix]=rng.permutation(schedule[ix])
 sims.append(base+score0(a&e))
log['placebo']=np.quantile(sims,[.05,.5,.95]).tolist()
print(json.dumps(log))

