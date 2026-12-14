import sys,csv,gzip,hashlib,json,math
from pathlib import Path
from datetime import datetime
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
R=Path(sys.argv[1])
P={2019:'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c',2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532'}
C=1577836800;E=1609459200;A=1569888000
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
assert EXTRA.is_dir()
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
h=(iid(S[train1,:,0],CODES,3)>iid(S[train0,:,0],CODES,3))
btc=T.copy();btc[j0]=h
w=S[tt]
p0=sum(iid(S[train0,:,j],w[:,:,j],3) for j in (0,1))
p1=sum(iid(S[train1,:,j],w[:,:,j],3) for j in (0,1))
eth=T.copy();eth[matched]=p1>p0
chain=np.where(matched,eth,btc)
L=[iid(S[train1,:,q],w[:,:,q],3)-iid(S[train0,:,q],w[:,:,q],3) for q in (0,1)]
both=np.sign(np.round(L[0],12))*np.sign(np.round(L[1],12))
agree=np.zeros(len(Y),bool);opp=agree.copy();ties=agree.copy()
agree[matched]=both>0;opp[matched]=both<0;ties[matched]=both==0
assert int(sum(agree)+sum(opp)+sum(ties))==sum(matched)
eth_alone=btc.copy();eth_alone[matched]=L[1]>0
gated_btc=np.where(agree,chain,btc)
gated_twin=np.where(matched&~agree,T,chain)
M=V.astype('datetime64[s]').astype('datetime64[M]')
out=dict(train=int(sum(m)),total=len(Y),paired=int(sum(matched)),btc_available=len(j0),months=[(str(m1),int(sum(M==m1)),int(sum((M==m1)&matched))) for m1 in np.unique(M)],pins=P,ethpins=PINS,arms={})
for name,r in [('TWIN',T),('BTC',btc),('ETH_else_BTC',eth_alone),('chain',chain),('strict_or_btc',gated_btc),('strict_or_twin',gated_twin)]:
 groups=np.array([[sum(j&(r==c)&(Y==c))-sum(j&(T==c)&(Y==c)) for c in (0,1)]+[sum(j&(Y==c)) for c in (0,1)] for day in np.unique(M) for j in [M==day]])
 idx=np.random.default_rng(42).integers(0,len(groups),(4096,len(groups)))
 w=groups[idx].sum(1)
 out['arms'][name]=dict(score=ba(r,Y),matched=ba(r[matched],Y[matched]),h1=ba(r[V<1593561600],Y[V<1593561600]),h2=ba(r[V>=1593561600],Y[V>=1593561600]),repairs=int(sum((r==Y)&(T!=Y))),harms=int(sum((r!=Y)&(T==Y))),p05_p95_pp=np.quantile(50*(w[:,:2]/w[:,2:]).sum(1),[.05,.95]).tolist())
out['subsets']={}
for name,m1 in [('sign_agree',agree),('sign_opposition',opp),('ties',ties),('not_matched',~matched)]:
 out['subsets'][name]={'n':int(sum(m1)),'n_chain_more_correct':int(sum(m1&(chain==Y)&(btc!=Y))),'n_chain_less_correct':int(sum(m1&(chain!=Y)&(btc==Y)))}
d=gated_twin!=T; pool=chain!=T
assert np.all(~d|pool)
masks=[]
for month in np.unique(M):
 for h in (False,True):
  for j in (False,True):
   k=(M==month)&(T==h)&(matched==j);count=int(sum(k&d))
   if count:masks.append((np.flatnonzero(k&pool),count))
W=np.where(T!=Y,1.,-1.)*.5/np.bincount(Y.astype(int),minlength=2)[Y.astype(int)]
rng=np.random.default_rng(42); vals=np.array([sum(W[rng.choice(a,i,replace=False)].sum() for a,i in masks) for _ in range(4096)])
out['matched_null']={'bascule':int(sum(d)),'candidate':float(W[d].sum()),'median':float(np.median(vals)),'ge_candidate':float(np.mean(vals>=W[d].sum()-1e-12))}
print(json.dumps(out))
