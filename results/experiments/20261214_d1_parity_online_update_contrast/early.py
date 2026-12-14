import sys,csv,gzip,hashlib,json,math
from pathlib import Path
from datetime import datetime
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
R=Path(sys.argv[1])
P={2019:'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c',2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532'}
C=1577836800;E=1609459200;A=1559347200;Q4=1569888000
def hash(f):return hashlib.sha256(f.read_bytes()).hexdigest()
F=R/'daily39/private_predictions.npz';assert hash(F)=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
z=np.load(F);t=z['t'];assert (t<1640995200).all() and (t%86400==0).all() and (np.diff(t)>0).all()
y=z['y'].astype(bool);cut=z['additive']>z['prior'];O=t-86400
B={}
for yr,h in P.items():
 f=R/f'input/BTCUSD_bitstamp_1min_{yr}.csv.gz';assert hash(f)==h
 with gzip.open(f,'rt') as s:
    for row in csv.DictReader(s):
       a=int(datetime.fromisoformat(row['datetime_utc']).timestamp())
       assert a%60==0
       if not A<=a<E:continue
       if a+60>=E:continue
       k=a-a%3600
       n,op,close,valid=B.get(k,(0,[],[],True))
       if n%5==0: op.append(float(row['open']))
       if n%5==4: close.append(float(row['close']))
       B[k]=(n+1,op,close,valid and (a-k)//60==n)
import io,zipfile
B={k:math.log(cl[-1]/op[0]) for k,(n,op,cl,g) in B.items() if n==60 and g}
PINS=[];U={};bad=0
EXTRA=Path(sys.argv[2])
paths=sorted(EXTRA.glob('ETHUSDT-1h-2019-??.zip'))+sorted((R/'exotic798/source').glob('ETHUSDT-1h-2020-??.zip'))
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
assert len(PINS)==15
rest=Path(sys.argv[3])
rpins={'2019-06-01':'af66b1588877c9b0081853f03ad0c8af0aac6c03a1c92ff0b57054e689bf0b5a','2019-07-01':'6ae616e12bad132a5cfc06837e261416059183c0890669974999623f9a29a66e'}
pause=int(datetime.fromisoformat('2019-06-07T20:00:00+00:00').timestamp())
for mo,h in rpins.items():
 f=rest/(mo+'.json');assert hash(f)==h
 rows=json.loads(f.read_text());a=int(datetime.fromisoformat(mo+'T00:00:00+00:00').timestamp())
 assert len(rows)==(720 if '06' in mo else 744)
 for i,row in enumerate(rows):
  k,e=int(row[0]),int(row[6]); assert k==1000*(a+i*3600)
  if pause<=k//1000<pause+10800:continue
  assert e-k==3599999 and k//1000 not in U
  U[k//1000]=math.log(float(row[4])/float(row[1]))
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
I=np.array(I);F=np.array(F);m=t[I]<C;tt=(O[I]>=C)&(t[I]<E);ev=(O>=C)&(t<E)
assert sum(m)>=70 and sum(ev)==365
def ba(p,q):return sum(float(np.mean(p[q==c]==c)) for c in (0,1))/2
q=cut[I][tt];l=y[I][tt]; ym=y[I][m]
out=dict(n=int(sum(tt)),monitor=int(sum(ev)),train=int(sum(m)),ref=ba(q,l),parent_ref=ba(cut[ev],y[ev]),global_ref=ba(cut,y),pins=P,ethpins=PINS,bad_eth=bad,arms={})
def iid(tr,te,k):
 cnt=np.bincount(tr.ravel(),minlength=k)+1
 return np.log(cnt/cnt.sum())[te].sum(axis=1)


D=I[tt];BM=ev;U=F[:,0];Y=y[I];tr=O[I];target=t[I]
u=np.arange(0,24,2);v=np.arange(1,24,2)
out=dict(n=int(sum(BM)),support=len(D),base=ba(cut[BM],y[BM]),pins=PINS,arms={})
M=O.astype('datetime64[s]').astype('datetime64[M]')
w=cut!=y
for name in ('fixed','expand','tail90','lag7'):
 out0=cut.copy();skipped=0;counts=[]
 for pos in np.flatnonzero(tt):
  gate=m if name=='fixed' else ((m|tt)&(target<tr[pos]-(7*86400 if name=='lag7' else 0)))
  j=np.flatnonzero(gate)
  if name=='tail90':j=j[-90:]
  assert (target[j]<tr[pos]).all()
  st=Y[j]
  if min(sum(st),sum(~st))<20:
   skipped+=1;continue
  counts.append(len(j))
  dirs=[]
  for groups in [[(u,u),(v,v)],[(u,v),(v,u)]]:
   a=[]
   for k in (0,1):
    p=sum(float(iid(U[j[st]][:,b,k],U[pos:pos+1][:,c,k],3)[0]-iid(U[j[~st]][:,b,k],U[pos:pos+1][:,c,k],3)[0]) for b,c in groups)
    a.append(np.sign(np.round(p,12)))
   oid=I[pos]
   dirs.append((a[0]>0) if a[0]*a[1]>0 else cut[oid])
  assert len(dirs)==2
  if dirs[0]==dirs[1]:out0[oid]=dirs[0]
 d=out0!=cut;rp=d&w;ha=d&~w
 block=np.array([[sum(j&rp&(y==c))-sum(j&ha&(y==c)) for c in (0,1)]+[sum(j&(y==c)) for c in (0,1)] for day in np.unique(M[BM]) for j in [BM&(M==day)]])
 z=block[np.random.default_rng(42).integers(0,len(block),(4096,len(block)))].sum(1)
 out['arms'][name]=dict(ba=ba(out0[BM],y[BM]),repairs=int(sum(BM&rp)),harms=int(sum(BM&ha)),class_repairs=[int(sum(BM&rp&(y==k))) for k in (0,1)],class_harms=[int(sum(BM&ha&(y==k))) for k in (0,1)],skipped=skipped,history=[min(counts),max(counts)] if counts else [],p05_pp=float(np.quantile(50*(z[:,:2]/z[:,2:]).sum(1),.05)))
print(json.dumps(out))
