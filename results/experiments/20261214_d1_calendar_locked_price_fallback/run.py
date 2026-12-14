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
EXTRA=Path(sys.argv[2]) if len(sys.argv)>2 else None
paths=sorted((R/'triangle864_sources').glob('ETHUSDT-1h-2021-??.zip'))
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
assert len(PINS)==11+bool(EXTRA)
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
assert sum(m)==174 and sum(tt)>=148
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
a=int(datetime(2021,7,1,tzinfo=None).replace(tzinfo=__import__('datetime').timezone.utc).timestamp())
b=int(datetime(2021,8,1,tzinfo=None).replace(tzinfo=__import__('datetime').timezone.utc).timestamp())
new=(O[I][tt]-2*3600>=a)&(O[I][tt]-25*3600<b)
out['new_count']=int(sum(new)) if EXTRA else 0
out['hash_train']=hashlib.sha256(F[m].tobytes()+I[m].tobytes()+ym.tobytes()).hexdigest()
old=(~new) if EXTRA else np.ones(q.size,dtype=bool)
if not EXTRA:assert not new.any()
assert sum(old)==148
out['hash_old']=hashlib.sha256(F[tt][old].tobytes()+I[tt][old].tobytes()+l[old].tobytes()).hexdigest()
D={}
for name in ['btc_iid','factorized']:
 S=F[:,0];L=[]
 for label in (False,True):
    a0=m & (y[I]==label)
    if name=='btc_iid':lp=iid(S[a0,:,0],S[tt,:,0],3)
    else:lp=sum(iid(S[a0,:,j],S[tt,:,j],3) for j in (0,1))
    L.append(lp)
 p=1/(1+np.exp(np.clip(L[0]-L[1],-700,700)));h=p>.5;k=cut.copy();k[I[tt]]=h
 D[name]=k[ev]
 def describe(mask):
    return dict(n=int(mask.sum()),ba=ba(h[mask],l[mask]),ref=ba(q[mask],l[mask]),
                brier=float(np.square(p[mask]-l[mask]).mean()),repair=int(sum(mask&(h==l)&(q!=l))),harm=int(sum(mask&(h!=l)&(q==l))))
 out['arms'][name]=dict(old=describe(old),all=describe(np.ones(l.size,bool)),parent=ba(k[ev],y[ev]),hash_old_dec=hashlib.sha256(h[old].tobytes()+p[old].tobytes()).hexdigest())
 if EXTRA:out['arms'][name]['new']=describe(new)

assert EXTRA and len(l)==180
Y=y[ev]; T=cut[ev]; V=O[ev]; assert len(Y)==183
M=V.astype('datetime64[s]').astype('datetime64[M]')
full_eth=np.isin(np.flatnonzero(ev),I[tt])
years=V.astype('datetime64[s]').astype('datetime64[D]')
wkday=(years.astype(int)+3)%7
lost=[]
for mon in np.unique(M):
 j=np.flatnonzero((M==mon)&(wkday==0))[0]
 assert j+6<len(M) and M[j]==M[j+6]
 lost.extend(V[j:j+7].tolist())
lost=set(lost)
btc_avail=[]; rows=[]
for j,o in enumerate(V):
  k=list(range(o-25*3600,o-3600,3600));assert len(k)==24 and k[-1]+3600==o-3600
  if all(u in B for u in k):
     btc_avail.append(j);rows.append(np.sign([B[u] for u in k]).astype(int)+1)
btc_avail=np.array(btc_avail);rows=np.array(rows)
q_btc=T.copy(); S=F[:,0]
a0=m & (y[I]==False);a1=m & (y[I]==True)
h0=iid(S[a0,:,0],rows,3);h1=iid(S[a1,:,0],rows,3)
q_btc[btc_avail]=h1>h0
assert np.array_equal(q_btc[full_eth],D['btc_iid'][full_eth])
actual=V.astype('datetime64[s]').astype('datetime64[M]')
out= {k:out[k] for k in ('pins','ethpins','hash_train','hash_old')}
out.update(train=int(sum(m)),total=len(Y),paired=int(sum(full_eth)),btc_available=len(rows),arms={})
baseline=T;eth=D['factorized']
mon=np.unique(M)
for name,q1 in [('TWIN',baseline),('btc_then_twin',q_btc),('eth_then_twin',eth),('chain_full',np.where(full_eth,eth,q_btc)),('chain_missing_july',np.where(full_eth&~((V-2*3600>=a)&(V-25*3600<b)),eth,q_btc)),('chain_first_week_missing',np.where(full_eth&~np.asarray([any(o-2*3600>=k and o-25*3600<k+86400 for k in lost) for o in V]),eth,q_btc))]:
 grouped=np.array([[sum(z&(q1==i)&(Y==i))-sum(z&(baseline==i)&(Y==i)) for i in (0,1)]+[sum(z&(Y==i)) for i in (0,1)] for k in mon for z in [M==k]])
 p=grouped[np.random.default_rng(42).integers(0,len(grouped),(4096,len(grouped)))].sum(1)
 out['arms'][name]=dict(score=ba(q1,Y),matched=ba(q1[full_eth],Y[full_eth]),p05_p95_pp=np.quantile(50*(p[:,:2]/p[:,2:]).sum(1),[.05,.95]).tolist(),btc_or_twin_changes=int(sum(q1!=baseline)),change_vs_full_feed=int(sum(q1!=np.where(full_eth,eth,q_btc))))
print(json.dumps(out))
