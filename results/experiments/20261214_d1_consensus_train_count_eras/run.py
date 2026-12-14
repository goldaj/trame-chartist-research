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
I=np.array(I);F=np.array(F);m=t[I]<C;tt=O[I]>=C;ev=O>=C
assert sum(m)>=200 and sum(ev)==364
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
assert EXTRA
calendar=np.flatnonzero(ev);V=O[ev];Y=y[ev];T=cut[ev]
matched=np.isin(calendar,I[tt]);assert sum(matched)==sum(tt)
CODES=[];j0=[]
for j,o in enumerate(V):
 k=np.arange(o-25*3600,o-3600,3600)
 assert len(k)==24 and k[-1]+3600==o-3600
 if all(i in B for i in k):
    j0.append(j);CODES.append([np.sign(B[i])+1 for i in k])
CODES=np.asarray(CODES,dtype=int);j0=np.asarray(j0)
S=F[:,0];Ytrain=y[I][m];train0=m&(y[I]==False);train1=m&(y[I]==True)
S=F[:,0]; assert sum(m)==355 and len(Y)==364
ids=np.flatnonzero(m); controls={'full':ids,'early_87':ids[:87],'late_87':ids[-87:],'spaced_87':ids[np.rint(np.linspace(0,len(ids)-1,87)).astype(int)]}
out=dict(n=len(Y),paired=int(sum(matched)),ref=ba(T,Y),arms={})
M=V.astype('datetime64[s]').astype('datetime64[M]'); decisions={}
for name,ind in controls.items():
 a0=ind[y[I][ind]==False];a1=ind[y[I][ind]==True];assert min(len(a0),len(a1))>0
 first=lambda j,u:iid(S[a1,:,j],u,3)-iid(S[a0,:,j],u,3)
 q_btc=T.copy();q_btc[j0]=first(0,CODES)>0
 X1=first(0,S[tt,:,0]);X2=first(1,S[tt,:,1])
 sign=(np.sign(np.round(X1,12))*np.sign(np.round(X2,12)))>0
 agree=np.zeros(len(Y),bool);agree[matched]=sign
 q=T.copy();q[~matched]=q_btc[~matched];q[agree]=(X1[sign]+X2[sign])>0
 decisions[name]=q
 w=T!=Y;d=q!=T
 b=np.array([[sum(m0&d&w&(Y==k))-sum(m0&d&~w&(Y==k)) for k in (0,1)]+[sum(m0&(Y==k)) for k in (0,1)] for v0 in np.unique(M) for m0 in [M==v0]])
 t0=b[np.random.default_rng(42).integers(0,len(b),(4096,len(b)))].sum(1)
 out['arms'][name]=dict(n=len(ind),train_positives=len(a1),truth_pos_fraction=float(np.mean(y[I][ind])),range=[str(k) for k in O[I][ind[[0,-1]]].astype('datetime64[s]')],agreement=int(sum(agree)),score=ba(q,Y),repairs=int(sum(d&w)),harms=int(sum(d&~w)),p05_p95_pp=np.quantile(50*(t0[:,:2]/t0[:,2:]).sum(1),[.05,.95]).tolist())
for name,q in decisions.items():out['arms'][name]['different_full']=int(sum(q!=decisions['full']))
assert abs(out['arms']['full']['score']-0.5819741452216987)<1e-12
print(json.dumps(out))
