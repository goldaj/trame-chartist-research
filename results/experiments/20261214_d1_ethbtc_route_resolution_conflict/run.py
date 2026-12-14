import sys,csv,gzip,hashlib,json,math
from pathlib import Path
from datetime import datetime
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
R=Path(sys.argv[1])
P={2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
C=1609459200;E=1640995200;A=1577836800
def hash(f):return hashlib.sha256(f.read_bytes()).hexdigest()
F=R/'daily39/private_predictions.npz';assert hash(F)=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
z=np.load(F);t=z['t'];assert (t<E).all() and (t%86400==0).all() and (np.diff(t)>0).all()
y=z['y'].astype(bool);cut=z['additive']>z['prior'];O=t-86400
B={}
for yr,h in P.items():
 f=R/f'input/BTCUSD_bitstamp_1min_{yr}.csv.gz';assert hash(f)==h
 with gzip.open(f,'rt') as s:
    for row in csv.DictReader(s):
       a=int(datetime.fromisoformat(row['datetime_utc']).timestamp())
       assert A<=a<E and a%60==0
       if a+60>=E:continue
       k=a-a%3600
       n,op,close,valid=B.get(k,(0,[],[],True))
       if n%5==0: op.append(float(row['open']))
       if n%5==4: close.append(float(row['close']))
       B[k]=(n+1,op,close,valid and (a-k)//60==n)
import io,zipfile
B={k:math.log(cl[-1]/op[0]) for k,(n,op,cl,g) in B.items() if n==60 and g}
PINS=[];U={};bad=0
EXTRA=Path(sys.argv[2]) if len(sys.argv)>2 else None
paths=sorted((R/'triangle864_sources').glob('ETHUSDT-1h-2021-??.zip'))+sorted((R/'exotic798/source').glob('ETHUSDT-1h-2020-??.zip'))
if EXTRA:
    assert EXTRA.name=='ETHUSDT-1h-2021-07.zip' and hash(EXTRA)=='7048eb9eec2a091a3550f16870b93165eb21885ba6e217dac28682aebf248241'
    paths.append(EXTRA)
for f in paths:
 h,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n==f.name and hash(f)==h
 PINS.append([n,h])
 with zipfile.ZipFile(f) as q:
    for row in csv.reader(io.TextIOWrapper(q.open(q.namelist()[0]))):
        if row[0]=='open_time':continue
        k,e=int(row[0]),int(row[6])
        if not(A*1000<=k<E*1000 and k%3600000==0 and e-k==3599999):bad+=1;continue
        assert k//1000 not in U
        U[k//1000]=math.log(float(row[4])/float(row[1]))
assert len(PINS)==23+bool(EXTRA)
QPIN=[]
def reader(stem,pattern):
 result={}
 for f in sorted(stem.glob(pattern)):
  h,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n==f.name and hash(f)==h
  QPIN.append([n,h])
  with zipfile.ZipFile(f) as q:
   for row in csv.reader(io.TextIOWrapper(q.open(q.namelist()[0]))):
    if row[0]=='open_time':continue
    k,e=int(row[0]),int(row[6])
    if not(A*1000<=k<E*1000 and k%3600000==0 and e-k==3599999):continue
    assert k//1000 not in result
    result[k//1000]=math.log(float(row[4])/float(row[1]))
 return result
direct=reader(R/'ethphase_sources','ETHBTC-1h-202[01]-??.zip')
btc=reader(R/'crossvenue02','BTCUSDT-1h-202[01]-??.zip')
assert len(QPIN)==48
def feats(o):
 k=list(range(o-25*3600,o-3600,3600));assert len(k)==24 and k[-1]+3600==o-3600
 if any(i not in U or i not in B or i not in direct or i not in btc for i in k):return None
 return np.array([[B[i],direct[i],U[i]-btc[i]] for i in k])
F=[];I=[]
for j,o in enumerate(O):
 v=feats(int(o))
 if v is not None:F.append(v);I.append(j)
I=np.array(I);F=np.array(F);m=t[I]<C;tt=(O[I]>=C)&(O[I]<1638316800);ev=(O>=C)&(O<1638316800)
assert sum(m)>=200 and sum(ev)==334
def ba(p,q):return sum(float(np.mean(p[q==c]==c)) for c in (0,1))/2
q=cut[I][tt];l=y[I][tt]; ym=y[I][m]
out=dict(n=int(sum(tt)),monitor=int(sum(ev)),train=int(sum(m)),ref=ba(q,l),parent_ref=ba(cut[ev],y[ev]),global_ref=ba(cut,y),pins=P,ethpins=PINS,bad_eth=bad,arms={})

from scipy.optimize import minimize
from scipy.special import expit,logit
pri=z['prior'];basep=z['additive'];p0=logit(np.clip(basep,1e-8,1-1e-8))
o=O.astype('datetime64[s]').astype('datetime64[M]');mask=ev;rr=I[tt]


out['routepins']=QPIN;pred={}
Z=np.sign(np.where(np.abs(F)<1e-16,0,F)).astype(int)+1
code=3*Z[:,:,0]+Z[:,:,1]
H=np.vstack([np.bincount(r,minlength=9) for r in code])
p1,p2=F[:,:,1],F[:,:,2]
a1,a2=p1.sum(1),p2.sum(1)
D=(Z[:,:,1]!=Z[:,:,2])
A=D.any(1)&(np.sign(a1)==np.sign(a2))
low=((np.abs(p1)*1e4<5)|(np.abs(p2)*1e4<5))
n=D.sum(1)
place=np.zeros_like(D)
for j,orig in enumerate(O[I]):
 if n[j]:
  rng=np.random.default_rng(int(orig//86400)+9010)
  cand=np.r_[np.flatnonzero(low[j]),np.flatnonzero(~low[j])]
  # Randomize the positions of the n low-amplitude-ranked flags in a 24-slot frame.
  assumed=np.zeros(24,bool);assumed[cand[:n[j]]]=True
  place[j]=rng.permutation(assumed)
assert np.array_equal(n,place.sum(1))
def skew(Z):return (Z[:,12:].sum(1)-Z[:,:12].sum(1))/24
K=np.c_[H,a1,a2];U1=np.c_[K,low.mean(1)];M=np.c_[U1,A,n/24]
out['conflict_dates']=int(sum(tt&D.any(1)));out['absorbed_dates']=int(sum(tt&A))
for name,x in [('hist',H),('daily_levels',K),('small',U1),('conflict',M),('position',np.c_[M,skew(D)]),('placebo_position',np.c_[M,skew(place)])]:
 s=x[m].std(0);x=(x-x[m].mean(0))/np.where(s>0,s,1.)
 f=x[m];l0=p0[I[m]];Y=y[I[m]]
 def loss(v):
  l=l0+f@v
  return np.mean(np.logaddexp(0,l)-Y*l)+.01*(v@v),f.T@(expit(l)-Y)/len(Y)+.02*v
 u=minimize(loss,np.zeros(f.shape[1]),method='BFGS',jac=True,tol=1e-8);assert u.success or np.linalg.norm(u.jac)<1e-6
 pp=basep.copy();pp[rr]=expit(p0[rr]+x[tt]@u.x);p=pp>pri;d=p!=cut;w=cut!=y;pred[name]=p
 block=np.array([[sum(j&d&w&(y==c))-sum(j&d&~w&(y==c)) for c in (0,1)]+[sum(j&(y==c)) for c in (0,1)] for day in np.unique(o[mask]) for j in [mask&(o==day)]])
 a=block[np.random.default_rng(42).integers(0,len(block),(4096,len(block)))].sum(1)
 out['arms'][name]=dict(ba=ba(p[mask],y[mask]),ba_common=ba(p[rr],y[rr]),brier=float(np.square(pp[mask]-y[mask]).mean()),repairs=int(sum(mask&d&w)),harms=int(sum(mask&d&~w)),p05_pp=float(np.quantile(50*(a[:,:2]/a[:,2:]).sum(1),.05)))
out['decisions_vs_hist']={k:int(sum(mask&(v!=pred['hist']))) for k,v in pred.items()}
out['base_brier']=float(np.square(basep[mask]-y[mask]).mean())
print(json.dumps(out))
