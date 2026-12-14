import sys,csv,gzip,hashlib,json,math
from pathlib import Path
from datetime import datetime
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
R=Path(sys.argv[1])
P={2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
C=1625097600;E=1640995200;A=1609459200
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
for f in sorted((R/'triangle864_sources').glob('ETHUSDT-1h-2021-??.zip')):
 h,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n==f.name and hash(f)==h
 PINS.append([n,h])
 with zipfile.ZipFile(f) as q:
    for row in csv.reader(io.TextIOWrapper(q.open(q.namelist()[0]))):
        if row[0]=='open_time':continue
        k,e=int(row[0]),int(row[6])
        if not(A*1000<=k<E*1000 and k%3600000==0 and e-k==3599999):bad+=1;continue
        assert k//1000 not in U
        U[k//1000]=math.log(float(row[4])/float(row[1]))
assert len(PINS)==11 and all('2021-07' not in p[0] for p in PINS)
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
assert sum(m)==174 and sum(tt)==148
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
def predict(name):
 S=F[:,0];L=[]
 for label in (False,True):
    a=m & (y[I]==label)
    if name=='btc_iid':lp=iid(S[a,:,0],S[tt,:,0],3)
    else:lp=sum(iid(S[a,:,j],S[tt,:,j],3) for j in (0,1))
    L.append(lp)
 return L[1]>L[0]
btc=predict('btc_iid');mix=predict('factorized')
assert abs(ba(mix,l)-.6006392694063927)<1e-12
assert abs(ba(btc,l)-.5932420091324201)<1e-12
B0=cut.copy();B1=cut.copy();B0[I[tt]]=btc;B1[I[tt]]=mix
assert abs(ba(B1[ev],y[ev])-.5630382775119618)<1e-12
def ci(o,y,k):
 stats={}
 for d in (7,14):
   _,code=np.unique((o-C)//(d*86400),return_inverse=True)
   n=int(code.max()+1); idx=np.random.default_rng(202612142024+d).integers(n,size=(4096,n))
   den=np.stack([np.bincount(code,weights=(y==v)) for v in (0,1)])
   das=den[:,idx].sum(-1);assert (das>0).all()
   def eff(p):
     cnt=np.stack([np.bincount(code,weights=(p==y)&(y==v)) for v in (0,1)])
     return .5*(cnt[:,idx].sum(-1)/das).sum(0)
   a,b,c=map(eff,k)
   def score(x):return np.quantile(x,[.025,.05,.975]).tolist()
   stats[d]=dict(blocks=n,absolute=score(a),vs_twin=score(a-b),vs_btc=score(a-c))
 return stats
print(json.dumps(dict(subset=ci(O[I[tt]],l,(mix,q,btc)),semester=ci(O[ev],y[ev],(B1[ev],cut[ev],B0[ev])))))
