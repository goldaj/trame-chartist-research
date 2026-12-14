import sys,csv,gzip,hashlib,json,math
from pathlib import Path
from datetime import datetime
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
R=Path(sys.argv[1])
P={2019:'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c',2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
C=1609459200;E=1640995200;A=1569888000; B20=1577836800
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
       if a<A:continue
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
paths+=sorted(Path(sys.argv[3]).glob('ETHUSDT-1h-2019-??.zip'))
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
assert len(PINS)==27 and EXTRA
def feats(o):
 k=list(range(o-25*3600,o-3600,3600));assert len(k)==24 and k[-1]+3600==o-3600
 if any(i not in U or i not in B for i in k):return None
 x=np.array([[B[i],U[i]] for i in k]);q=np.sign(x).astype(int)+1
 p=np.random.default_rng(o//86400+20812).permutation(len(q))
 return q,q[p]
F=[];I=[]
for j,o in enumerate(O):
 v=feats(int(o))
 if v is not None:F.append(v);I.append(j)
I=np.array(I);F=np.array(F);m=(t[I]<C)&(O[I]-25*3600>=B20); m19=(t[I]<B20)&(O[I]<B20);tt=O[I]>=C;ev=O>=C
assert sum(m)==355 and sum(tt)==357 and sum(m19)>70 and not (m&m19).any()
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
Y=y[ev]; T=cut[ev]; V=O[ev]; D={}
matcher=np.isin(V,O[I][tt]); oldpins={}
for key,seedtrain in [('old',m),('plus',m|m19)]:
 for name in ['btc_iid','factorized']:
  S=F[:,0]; LL=[]
  for label in (False,True):
    a0=seedtrain & (y[I]==label)
    LL.append(sum(iid(S[a0,:,j],S[tt,:,j],3) for j in range(1 if name=='btc_iid' else 2)))
  p=1/(1+np.exp(np.clip(LL[0]-LL[1],-700,700))); h=p>.5
  P=T.copy(); P[matcher]=h; D[key,name]=(P,p)
  def score(g):
    return dict(n=int(g.sum()),ref=ba(T[g],Y[g]),ba=ba(P[g],Y[g]),repair=int(sum(g&(P==Y)&(T!=Y))),harm=int(sum(g&(P!=Y)&(T==Y))))
  out['arms'][key+'_'+name]=dict(n_train=int(sum(seedtrain)),full=score(np.ones(Y.size,bool)),matched=score(matcher),brier=float(np.square(p-l).mean()),sha_decision_and_prob=hashlib.sha256(h.tobytes()+p.tobytes()).hexdigest())
assert out['arms']['old_factorized']['matched']['ba']==0.5687770868664028
assert out['arms']['old_factorized']['brier']==0.2449178096425393
assert out['arms']['old_btc_iid']['matched']['ba']==0.5272752967778406
assert out['arms']['old_btc_iid']['brier']==0.24842548915023335
out['new_train']=int(sum(m19));out['n_all']=int(sum(ev));out['changes']={}
for name in ['btc_iid','factorized']:
 a,b=D['old',name][0],D['plus',name][0]
 out['changes'][name]=dict(n=int(sum(a!=b)),repair=int(sum((a!=Y)&(b==Y))),harm=int(sum((a==Y)&(b!=Y))))
MM=V.astype('datetime64[s]').astype('datetime64[M]'); groups=[np.flatnonzero(MM==j) for j in np.unique(MM)]; rng=np.random.default_rng(141042);ds=[]
for dr in rng.integers(len(groups),size=(4096,len(groups))):
 i=np.concatenate([groups[j] for j in dr]); z=Y[i]
 ds.append([ba(D['plus',k][0][i],z)-ba(D['old',k][0][i],z) for k in ('btc_iid','factorized')]+[ba(D['plus','factorized'][0][i],z)-ba(T[i],z)])
out['ci05']=np.quantile(ds,.05,axis=0).tolist();out['ci95']=np.quantile(ds,.95,axis=0).tolist()
print(json.dumps(out))
