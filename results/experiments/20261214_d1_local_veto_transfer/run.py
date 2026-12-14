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
paths=sorted((R/'triangle864_sources').glob('ETHUSDT-1h-2021-??.zip'))
if EXTRA:
    assert EXTRA.name=='ETHUSDT-1h-2021-07.zip' and hash(EXTRA)=='7048eb9eec2a091a3550f16870b93165eb21885ba6e217dac28682aebf248241'
    paths.append(EXTRA)
paths+=sorted((R/'exotic798/source').glob('ETHUSDT-1h-2020-??.zip'))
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
assert len(PINS)==24 and EXTRA
def feats(o):
 k=list(range(o-25*3600,o-3600,3600));assert len(k)==24 and k[-1]+3600==o-3600
 if any(i not in U or i not in B for i in k):return None
 x=np.array([[B[i],U[i]] for i in k]);q=x
 p=np.random.default_rng(o//86400+20812).permutation(len(q))
 return q,q[p]
F=[];I=[]
for j,o in enumerate(O):
 v=feats(int(o))
 if v is not None:F.append(v);I.append(j)
I=np.array(I);F=np.array(F);m=t[I]<C;tt=O[I]>=C;ev=O>=C
assert 330<=sum(m)<366 and 345<=sum(tt)<=365
def ba(p,q):return sum(float(np.mean(p[q==c]==c)) for c in (0,1))/2
q=cut[I][tt];l=y[I][tt]; ym=y[I][m]
out=dict(n=int(sum(tt)),monitor=int(sum(ev)),train=int(sum(m)),ref=ba(q,l),parent_ref=ba(cut[ev],y[ev]),global_ref=ba(cut,y),pins=P,ethpins=PINS,bad_eth=bad,arms={})
def iid(tr,te,k):
 cnt=np.bincount(tr.ravel(),minlength=k)+1
 return np.log(cnt/cnt.sum())[te].sum(axis=1)
def markov(tr,te,k):
 start=np.bincount(tr[:,0],minlength=k)+1
 counts=np.bincount((tr[:,:-1]*k+tr[:,1:]).ravel(),minlength=k*k).reshape(k,k)+1
 lp=np.log(counts/counts.sum(axis=1,keepdims=True))
 return np.log(start/start.sum())[te[:,0]]+lp[te[:,:-1],te[:,1:]].sum(axis=1)
def first(w,dr,local):
 x=dr*w; armed=np.zeros(2 if local else 1,dtype=bool); prev=None
 for i,r in enumerate(x):
  if prev is not None and (prev>0).all() and armed.any():return i+1
  if local:
   armed[r>=.001]=True;armed[r<=-.001]=False
  else:
   if (r>=.001).any():armed[0]=True
   if (r<=-.001).any():armed[0]=False
  prev=r
 return 0
def logit(q):q=np.clip(q,1e-8,1-1e-8);return np.log(q/(1-q))
def features(w,j):
 x=w[0]; assert x.shape==(24,2)
 base=[logit(z['additive'][j])-logit(z['prior'][j]),*np.sign(x[-1]),*(x>=.001).sum(axis=0),*(x<=-.001).sum(axis=0)]
 like=[first(x,d,local) for local in (False,True) for d in (1,-1)]
 return base,like
# Read benchmark once because NPZ fields are compressed.
values={k:z[k] for k in ('additive','prior')};z=values
G,L=zip(*(features(f,j) for f,j in zip(F,I))); G=np.asarray(G);L=np.asarray(L)
assert ((L[:,:2]==0)|(L[:,2:]!=0)&(L[:,2:]<=L[:,:2])).all()
H=np.divide(1.,L,out=np.zeros(L.shape,float),where=L!=0)
Y=y[ev]; T=cut[ev]; V=O[ev]; D={}
matcher=np.isin(V,O[I][tt]);dis={}
for name,W in [('content',G),('flat',np.column_stack([G,H[:,:2]])),('local',np.column_stack([G,H[:,2:]]))]:
 sc=StandardScaler().fit(W[m]); model=LogisticRegression(C=.1,max_iter=150).fit(sc.transform(W[m]),ym)
 p=model.predict_proba(sc.transform(W[tt]))[:,1];Q=T.copy();Q[matcher]=p>.5;D[name]=Q
 dis[name]=dict(matched=ba(Q[matcher],Y[matcher]),full=ba(Q,Y),brier=float(np.square(p-l).mean()),repair=int(sum((Q==Y)&(T!=Y))),harm=int(sum((Q!=Y)&(T==Y))))
MM=V.astype('datetime64[s]').astype('datetime64[M]'); groups=[np.flatnonzero(MM==m) for m in np.unique(MM)]; rng=np.random.default_rng(141037);ds=[]
for dr in rng.integers(len(groups),size=(4096,len(groups))):
 i=np.concatenate([groups[j] for j in dr]); z=Y[i]; q=ba(D['local'][i],z)
 ds.append([q-ba(w[i],z) for w in (T,D['flat'],D['content'])])
print(json.dumps(dict(train=int(sum(m)),matched=int(sum(tt)),monitor=len(Y),ref_matched=ba(T[matcher],Y[matcher]),ref_full=ba(T,Y),arms=dis,blocks=len(groups),q05=np.quantile(ds,.05,axis=0).tolist(),q95=np.quantile(ds,.95,axis=0).tolist(),emitted=(L[tt]!=0).sum(axis=0).tolist(),delay_mean=[float(np.mean(d[d!=0])) for d in L[tt].T],changed_rank=(L[tt,:2]!=L[tt,2:]).sum(axis=0).tolist(),sources=PINS)))
