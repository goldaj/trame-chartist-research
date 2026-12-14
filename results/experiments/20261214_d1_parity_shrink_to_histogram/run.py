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
def markov(tr,te,k):
 start=np.bincount(tr[:,0],minlength=k)+1
 counts=np.bincount((tr[:,:-1]*k+tr[:,1:]).ravel(),minlength=k*k).reshape(k,k)+1
 lp=np.log(counts/counts.sum(axis=1,keepdims=True))
 return np.log(start/start.sum())[te[:,0]]+lp[te[:,:-1],te[:,1:]].sum(axis=1)

D=I[tt];BM=ev;Ltarget=y[D];R=F[:,0];Fte=R[tt]
out=dict(matched=len(D),monitor=int(sum(BM)),base=ba(cut[BM],y[BM]),base_common=ba(cut[D],Ltarget),ethpins=PINS,restpins=rpins,btcpins=P,arms={})
M=O.astype('datetime64[s]').astype('datetime64[M]')
w=cut!=y
G={'iid':[np.arange(24)],'parity':[np.arange(0,24,2),np.arange(1,24,2)]}
pred={}
for cohort,train in [('original',m & (O[I]>=Q4+25*3600)),('extended',m)]:
 out[cohort]=int(sum(train));Ftr=R[train];trg=y[I][train]
 V={name:np.array([sum(iid(Ftr[trg][:,i,j],Fte[:,i,j],3)-iid(Ftr[~trg][:,i,j],Fte[:,i,j],3) for i in g) for j in (0,1)]) for name,g in G.items()}
 for lam in (0,.25,.5,.75,1):
  name='iid' if lam==0 else 'parity' if lam==1 else f'shrink_{lam}'
  v=(1-lam)*V['iid']+lam*V['parity']
  a,b=np.sign(np.round(v,12));agree=a*b>0;p=cut.copy();p[D]=np.where(agree,a>0,cut[D]);pred[cohort,name]=p;d=p!=cut
  block=np.array([[sum(j&d&w&(y==c))-sum(j&d&~w&(y==c)) for c in (0,1)]+[sum(j&(y==c)) for c in (0,1)] for day in np.unique(M[BM]) for j in [BM&(M==day)]])
  z=block[np.random.default_rng(42).integers(0,len(block),(4096,len(block)))].sum(1)
  out['arms'][cohort+'_'+name]=dict(agree=int(sum(agree)),score=ba(p[BM],y[BM]),score_common=ba(p[D],Ltarget),changed=int(sum(BM&d)),repairs=int(sum(BM&d&w)),harms=int(sum(BM&d&~w)),p05_pp=float(np.quantile(50*(z[:,:2]/z[:,2:]).sum(1),.05)))
assert out['original']==87 and out['extended']>87 and out['matched']==357
pa,pb=pred['extended','parity'],pred['original','parity']
d=pa!=pb;w=pb!=y
block=np.array([[sum(j&d&w&(y==c))-sum(j&d&~w&(y==c)) for c in (0,1)]+[sum(j&(y==c)) for c in (0,1)] for day in np.unique(M[BM]) for j in [BM&(M==day)]])
z=block[np.random.default_rng(42).integers(0,len(block),(4096,len(block)))].sum(1)
out['extension']=dict(changed=int(sum(BM&d)),repairs=int(sum(BM&d&w)),harms=int(sum(BM&d&~w)),p05_p95_pp=np.quantile(50*(z[:,:2]/z[:,2:]).sum(1),[.05,.95]).tolist())
print(json.dumps(out))
