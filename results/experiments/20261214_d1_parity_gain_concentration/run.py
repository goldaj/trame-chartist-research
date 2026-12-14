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
P=[('iid',[(np.arange(24),np.arange(24))]),('halves',[(np.arange(12),np.arange(12)),(np.arange(12,24),np.arange(12,24))]),('half_transport',[(np.arange(12),np.arange(12,24)),(np.arange(12,24),np.arange(12))]),('parity',[(np.arange(0,24,2),np.arange(0,24,2)),(np.arange(1,24,2),np.arange(1,24,2))])]
P=[u for u in P if u[0] in ("iid","parity")]
for name,g in P:
 v=np.array([sum(iid(Ftr[trg][:,i,j],Fte[:,k,j],3)-iid(Ftr[~trg][:,i,j],Fte[:,k,j],3) for i,k in g) for j in (0,1)])
 a,b=np.sign(np.round(v,12));agree=a*b>0;p=cut.copy();p[D]=np.where(agree,a>0,cut[D]);d=p!=cut
 block=np.array([[sum(j&d&w&(y==c))-sum(j&d&~w&(y==c)) for c in (0,1)]+[sum(j&(y==c)) for c in (0,1)] for day in np.unique(M[BM]) for j in [BM&(M==day)]])
 z=block[np.random.default_rng(42).integers(0,len(block),(4096,len(block)))].sum(1)
 out['arms'][name]=dict(agree=int(sum(agree)),score=ba(p[BM],y[BM]),score_common=ba(p[D],Ltarget), repairs=int(sum(BM&d&w)),harms=int(sum(BM&d&~w)),p05_p95_pp=np.quantile(50*(z[:,:2]/z[:,2:]).sum(1),[.05,.95]).tolist())
 dow=(O//86400+3)%7
 def group(j):
    rp=[int(sum(j&d&w&(y==c))) for c in (0,1)]
    ha=[int(sum(j&d&~w&(y==c))) for c in (0,1)]
    pp=50*sum((rp[c]-ha[c])/sum(BM&(y==c)) for c in (0,1))
    return dict(n=int(sum(j)),rep=rp,harm=ha,pp=float(pp))
 out['arms'][name]['by_month']={str(k):group(BM&(M==k)) for k in np.unique(M[BM])}
 out['arms'][name]['by_weekday']={str(k):group(BM&(dow==k)) for k in range(7)}
 out['arms'][name]['leave_one_month']={str(k):dict(score=ba(p[BM&(M!=k)],y[BM&(M!=k)]),base=ba(cut[BM&(M!=k)],y[BM&(M!=k)])) for k in np.unique(M[BM])}
print(json.dumps(out))
