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
def decode(q,vector):
    marks=[];seen=np.zeros(2,dtype=bool);bal=np.zeros(2,dtype=int);last=0
    for j,w in enumerate(q,1):
       seen|=w!=0;bal+=w
       if seen.all() and ((bal==0).all() if vector else bal.sum()==0):
          marks.append(j);seen[:]=False;bal[:]=0;last=j
    return [len(marks),marks[0] if marks else 0,len(q)-last,np.abs(bal).sum()]
assert decode(np.array([[1,-1],[0,1],[-1,0]]),True)[:2]==[1,3]
assert decode(np.array([[1,-1],[0,1],[-1,0]]),False)[:2]==[2,1]
def feats(o):
 k=list(range(o-25*3600,o-3600,3600));assert len(k)==24 and k[-1]+3600==o-3600
 if any(i not in U or i not in B for i in k):return None
 x=np.array([[B[i],U[i]] for i in k]);q=np.sign(x).astype(int);sp=q.copy();sp[:,1]=sp[np.random.default_rng(o//86400+20812).permutation(len(q)),1]
 base=np.r_[x.sum(0),abs(x).mean(0),(q>0).sum(0),(q<0).sum(0)]
 return np.r_[base,decode(q,False),decode(q,True),decode(sp,True)]
F=[];I=[]
for j,o in enumerate(O):
 v=feats(int(o))
 if v is not None:F.append(v);I.append(j)
I=np.array(I);F=np.array(F);m=t[I]<C;tt=O[I]>=C;ev=O>=C
def ba(p,q):return sum(float(np.mean(p[q==c]==c)) for c in (0,1))/2
q=cut[I][tt];l=y[I][tt]
out=dict(n=int(sum(tt)),monitor=int(sum(ev)),train=int(sum(m)),ref=ba(q,l),parent_ref=ba(cut[ev],y[ev]),global_ref=ba(cut,y),tokens=[int(sum(F[tt][:,i]>0)) for i in (8,12,16)],pins=P,ethpins=PINS,bad_eth=bad,arms={})
for name,cols in [('simple',range(8)),('scalar',range(12)),('vector',list(range(8))+list(range(12,16))),('shuffled',list(range(8))+list(range(16,20)))]:
 x=F[:,cols];sc=StandardScaler().fit(x[m]);M=LogisticRegression(C=1,max_iter=500,tol=1e-8).fit(sc.transform(x[m]),y[I][m]);p=M.predict_proba(sc.transform(x[tt]))[:,1]
 h=p>.5;k=cut.copy();k[I[tt]]=h
 out['arms'][name]=dict(ba=ba(h,l),parent=ba(k[ev],y[ev]),brier=float(np.square(p-l).mean()),repair=int(sum((h==l)&(q!=l))),harm=int(sum((h!=l)&(q==l))))
print(json.dumps(out))
