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
I=np.array(I);F=np.array(F);m=t[I]<1593561600
assert sum(m)>=150 and EXTRA
def iid(tr,te,k):
 cnt=np.bincount(tr.ravel(),minlength=k)+1
 return np.log(cnt/cnt.sum())[te].sum(axis=1)
from scipy.special import expit
S=F[:,0];Ytrain=y[I][m];train0=m&(y[I]==False);train1=m&(y[I]==True)
r0=sum(iid(S[train0,:,j],S[:,:,j],3) for j in (0,1))
r1=sum(iid(S[train1,:,j],S[:,:,j],3) for j in (0,1))
qbase=z['additive']; prior=z['prior']; Bp=qbase.copy();H=np.zeros(len(t),bool)
for j,o in enumerate(O):
 k=np.arange(o-25*3600,o-3600,3600)
 if any(i not in B for i in k): continue
 q=np.asarray([[np.sign(B[i])+1 for i in k]],dtype=int)
 l0=iid(S[train0,:,0],q,3)[0];l1=iid(S[train1,:,0],q,3)[0]
 Bp[j]=expit(l1-l0);H[j]=True
p=Bp.copy();p[I]=expit(r1-r0)
v=np.where(H,p>.5,cut)
assert H[I].all()
w=v!=cut;cal=(O>=1593561600)&(t<C)&w;E=(O>=C)&(t<E)
assert E.sum()==364 and cal.sum()>=30 and np.unique(y[cal]).size==2
margin=np.abs(qbase-prior)
X=np.c_[cut,np.abs(p-.5),margin]
norm=StandardScaler().fit(X[cal]);X=norm.transform(X)
cx=np.bincount(y[cal].astype(int),minlength=2)
m0=LogisticRegression(C=1.,max_iter=250).fit(X[cal],(cut!=y)[cal],sample_weight=.5*sum(cal)/cx[y[cal].astype(int)])
gate=m0.predict_proba(X)[:,1]>=.55
arms={'TWIN':cut,'chain':v,'confidence_witness':np.where(w&(margin<=np.median(margin[cal])),v,cut),'learned_gate':np.where(w&gate,v,cut)}
M=O.astype('datetime64[s]').astype('datetime64[M]')
def ba(q,y):return float(np.mean([(q[y==c]==c).mean() for c in (0,1)]))
out=dict(train=int(m.sum()),calibration=int(sum(cal)),calibration_correct_chain=int(sum(cal&(v==y))),monitor=int(sum(E)),disputed=int(sum(E&w)),ref=ba(cut[E],y[E]),gate_coefficients=m0.coef_.ravel().tolist(),th_conf=float(np.median(margin[cal])),arms={})
for name,r in arms.items():
  g=r!=cut
  bs=np.array([[sum(z0&(r==c)&(y==c))-sum(z0&(cut==c)&(y==c)) for c in (0,1)]+[sum(z0&(y==c)) for c in(0,1)] for k in np.unique(M[E]) for z0 in [E&(M==k)]])
  ex=bs[np.random.default_rng(42).integers(0,len(bs),(4096,len(bs)))].sum(1)
  out['arms'][name]=dict(score=ba(r[E],y[E]),repair=int(sum(E&g&(r==y))),harm=int(sum(E&g&(r!=y))),p05_p95_pp=np.quantile(50*(ex[:,:2]/ex[:,2:]).sum(1),[.05,.95]).tolist())
print(json.dumps(out))
