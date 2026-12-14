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
UO=O[I][tt];D=I[tt];BM=O>=C;Ltarget=y[D];trg=y[I][m]
R=F[:,0];Ftr=R[m];Fte=R[tt]
out=dict(train=int(sum(m)),matched=int(sum(tt)),monitor=int(sum(BM)),base=ba(cut[BM],y[BM]),base_common=ba(cut[D],Ltarget),ethpins=PINS,arms={})
M=O.astype('datetime64[s]').astype('datetime64[M]')
w=cut!=y
par=[np.arange(0,24,2),np.arange(1,24,2)]
def strength(u):
 L=np.array([sum(iid(Ftr[trg][:,i,j],u[:,i,j],3)-iid(Ftr[~trg][:,i,j],u[:,i,j],3) for i in par) for j in (0,1)])
 a,b=np.sign(np.round(L,12))
 return a,a*b>0,np.min(np.abs(L),axis=0)
_,ear,conf0=strength(Ftr)
Q=np.quantile(conf0[ear],[0,.25,.5,.75])
sg,agree,conf=strength(Fte)
idx={d:j for j,d in enumerate(UO)}
prev=np.array([idx.get(o-86400,-1) for o in UO]);both=prev>=0;prev=np.maximum(prev,0)
assert np.all(UO[prev[both]]==UO[both]-86400)
out.update(both=int(sum(both)),thresholds=[float(v) for v in Q])
for label,J in [('current',conf),('previous',conf[prev])]:
 for n,thr in enumerate(Q):
    active=agree&both&(J>=thr)
    p=cut.copy();p[D]=np.where(active,sg>0,cut[D]);d=p!=cut
    out['arms'][label+str(n)]=dict(activated=int(sum(active)),score=ba(p[BM],y[BM]),rep=int(sum(BM&d&w)),harm=int(sum(BM&d&~w)))
p=cut.copy();p[D]=np.where(agree&both,sg>0,cut[D]);out['same_mask_no_threshold']=ba(p[BM],y[BM])
print(json.dumps(out))
