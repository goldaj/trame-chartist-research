import sys,json,hashlib,zipfile,io,csv
from pathlib import Path
import numpy as np
pins={}
def read(roots,slug,expected,extra=None):
 out={};files=sorted(f for root in roots for f in Path(root).glob(f'{slug}-1h-202[01]-??.zip'))
 if extra:files.append(Path(extra))
 assert len(files)==expected
 for f in files:
  h,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n==f.name and hashlib.sha256(f.read_bytes()).hexdigest()==h and n not in pins
  pins[n]=h
  with zipfile.ZipFile(f) as z:
   for row in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))):
    if row[0]=='open_time':continue
    k,cl=int(row[0]),int(row[6]); assert 1577836800000<=k<1640995200000 and cl<1640995200000 and k%3600000==0
    if cl-k!=3599999:continue
    assert k//1000 not in out
    out[k//1000]=float(np.log(float(row[4])/float(row[1])))
 return out
btc=read(sys.argv[2:3],'BTCUSDT',24);eth=read(sys.argv[3:5],'ETHUSDT',24,sys.argv[6]);gold=read(sys.argv[5:6],'PAXGUSDT',16)
f=Path(sys.argv[1]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (t%86400==0).all() and (np.diff(t)>0).all()
O=t-86400;y=z['y'].astype(bool);cut=z['additive']>z['prior']
X=[];I=[]
for j,o in enumerate(O):
 k=range(int(o)-25*3600,int(o)-3600,3600)
 if any(t not in q for q in (btc,eth,gold) for t in k) or any(t-86400 not in gold for t in k):continue
 X.append([[btc[t],eth[t],gold[t],gold[t-86400]] for t in k]);I.append(j)
I=np.asarray(I);X=np.asarray(X)
C=1609459200;A=t[I]<C;B=O>=C;S=O[I]>=C
M=O.astype('datetime64[s]').astype('datetime64[M]')
u=np.arange(0,24,2);v=np.arange(1,24,2)
w=cut!=y
def ba(g):return float(np.mean([(g[B&(y==c)]==c).mean() for c in (0,1)]))
def measure(p):
 d=p!=cut;rp=d&w;ha=d&~w
 m=np.array([[sum(j&rp&(y==c))-sum(j&ha&(y==c)) for c in (0,1)]+[sum(j&(y==c)) for c in (0,1)] for k in np.unique(M[B]) for j in [B&(M==k)]])
 b=m[np.random.default_rng(42).integers(0,len(m),(4096,len(m)))].sum(1)
 return dict(ba=ba(p),repairs=int(sum(B&rp)),harms=int(sum(B&ha)),p05_pp=float(np.quantile(50*(b[:,:2]/b[:,2:]).sum(1),.05)))
out=dict(train=int(sum(A)),matched=int(sum(S)),monitor=int(sum(B)),base=ba(cut),pins=pins,arms={});pred={}
def scores(x,u,k,j):
 a=np.bincount(x[A&(y[I]==1)][:,u,j].ravel(),minlength=3)+1
 b=np.bincount(x[A&(y[I]==0)][:,u,j].ravel(),minlength=3)+1
 return (np.log(a/a.sum())-np.log(b/b.sum()))[x[S][:,k,j]].sum(1)
for name,Z in [('usdt',X[:,:,:2]),('paxg',X[:,:,:2]-X[:,:,2,None]),('lag_paxg',X[:,:,:2]-X[:,:,3,None])]:
 d=np.sign(Z).astype(int)+1;q=[]
 for g in [[(u,u),(v,v)],[(u,v),(v,u)]]:
  f=np.array([sum(scores(d,a,b,j) for a,b in g) for j in (0,1)])
  a,b=np.sign(np.round(f,12));n=cut.copy();n[I[S]]=np.where(a*b>0,a>0,cut[I[S]])
  q.append(n)
 p=np.where(q[0]==q[1],q[0],cut)
 out['arms'][name]=measure(p);pred[name]=p
p=np.where(pred['usdt']==pred['paxg'],pred['usdt'],cut)
out['arms']['concordance']=measure(p);out['gold_vs_usdt_changes']=int(sum(B&(pred['usdt']!=pred['paxg'])))
print(json.dumps(out))
