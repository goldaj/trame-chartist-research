import numpy as np,sys,json,hashlib
from pathlib import Path
from itertools import combinations
files=list(map(Path,sys.argv[1:-1]));assert len(files)==4
hs=['2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383','204059377f0098d2b4985c343d3b355bdb49cef80da10abdd686c03f2cbbcbdb','930154dc45fc5e766e052c52cb07b47296d4b702d159d5968f427867d5ef8ccd','b8f61f41e02140fbbf84c83196fa23f2ed7a30ae898dd88f22dbaaa7d7d368ac']
for f,h in zip(files,hs):assert hashlib.sha256(f.read_bytes()).hexdigest()==h
maps=list(map(np.load,files))
t=maps[0]['t'];assert len(t)==1826 and max(t)<1640995200 and np.all(np.diff(t)>0)
y=maps[0]['y'].astype(bool);p=maps[0]['prior'];b=maps[0]['additive']>p
W=[]
for a,k,bk,n in zip(maps[1:],('oilsync','cross','cross'),('additive','base','base'),(75,285,9)):
 assert np.array_equal(a['t'],t) and np.array_equal(a['prior'],p) and np.array_equal(a['y'],y) and np.array_equal(a[bk]>p,b)
 v=(a[k]>p)!=b;assert v.sum()==n,(k,v.sum(),n);W.append(v)
A=np.stack(W); assert np.unique(A,axis=0).shape[0]==3
e=b!=y
orig=t-86400; M=orig.astype('datetime64[s]').astype('datetime64[M]'); Y=t.astype('datetime64[s]').astype('datetime64[Y]')

from scipy.special import expit
from scipy.optimize import minimize
from sklearn.metrics import roc_auc_score
from datetime import datetime, date, time, timedelta, timezone
from zoneinfo import ZoneInfo
from pathlib import Path
from io import TextIOWrapper
from collections import Counter
import csv, zipfile, json, hashlib, sys

H=3600;D=24*H
def read(yr,expected):
 f=Path(sys.argv[-1])/f'XAUUSD-M1-{yr}.zip'; sha=hashlib.sha256(f.read_bytes()).hexdigest()
 assert sha==expected
 EST=timezone(timedelta(hours=-5));NY=ZoneInfo('America/New_York')
 start=int(datetime(yr,1,1,tzinfo=timezone.utc).timestamp());stop=int(datetime(yr+1,1,1,tzinfo=timezone.utc).timestamp())
 clk={};minutes=set();prev=-1;excluded=0;seen={};duplicates=0;reversals=0;maxnew=-1
 with zipfile.ZipFile(f) as z:
  assert z.testzip() is None
  names=[n for n in z.namelist() if n.endswith('.csv')];assert len(names)==1
  with z.open(names[0]) as r:
   for row in csv.reader(TextIOWrapper(r),delimiter=';'):
    assert len(row)==6
    t=int(datetime.strptime(row[0],'%Y%m%d %H%M%S').replace(tzinfo=EST).timestamp())
    if not start<=t<stop:excluded+=1;continue
    assert t%60==0
    reversals+=int(t<prev)
    prev=t
    if t in seen:
     assert tuple(row[1:])==seen[t];duplicates+=1;continue
    assert t>maxnew
    maxnew=t;seen[t]=tuple(row[1:])
    minutes.add(t);clk[t]=float(row[4]);assert clk[t]>0
 
 hist=Counter(t//H for t in clk)
 hourly=list(range(start+H,stop,H))
 h={t:clk[t-60] for t in hourly if hist[t//H-1]==60}
 days=[date(yr,1,1)+timedelta(days=k) for k in range((date(yr+1,1,1)-date(yr,1,1)).days) if (date(yr,1,1)+timedelta(days=k)).weekday()<5]
 anchors=[int(datetime.combine(d,time(16),tzinfo=NY).timestamp()) for d in days]
 a={t:clk[t-60] for t in anchors if all(t-i*60 in clk for i in range(1,6))}
 assert (duplicates,reversals)==((0,0) if yr==2018 else (60,1)) and excluded==0
 return {'H1':(hourly,h),'D1':(anchors,a)}

fxhash=['625f521a364aba0887d5acd27405a9e001a426d686ac1e4e15377356e9bd5c4f','0ba9fcfbe1a0b640329de9f2b3682d67449d708a92b144f19e51e74480201d79','4942ba4cc97b85b8fa3ec62a6a35925632722910eeb5478b1a87d728d62a3d11','312229c9db5b39138c41b1e488d00ed32e158a0d1fc3f23a225b223c3271c0a4']
grid=[];prices={}
for k,h in zip((2018,2019,2020,2021),fxhash):
 gg,v=read(k,h)['D1'];grid.extend(gg);prices.update(v)
grid=np.array(grid);assert max(grid)<1640995200 and np.all(np.diff(grid)>0)
def get(o):
 i=np.searchsorted(grid,o-H,side='right')-1
 if i<1 or o-grid[i]>18*H:return np.nan
 if grid[i] not in prices or grid[i-1] not in prices:return np.nan
 assert H<=o-grid[i]<=18*H
 return np.log(prices[grid[i]]/prices[grid[i-1]])
xx=np.array([[get(v),get(v-7*D)] for v in orig])
u=A.any(0);common=np.isfinite(xx).all(1);ready=u&common
tr=ready&(t<1577836800)
F=np.c_[b,abs(maps[0]['additive']-p),A.sum(0),xx[:,0],abs(xx[:,0]),xx[:,1],abs(xx[:,1])]
out={'train':int(sum(tr)),'years':{}}
for yr in (2018,2019,2020,2021):
 w=Y==np.datetime64(str(yr),'Y')
 out['years'][yr]={'n':int(sum(w)),'n_common':int(sum(w&common)),'eligible':int(sum(w&ready))}
if sum(tr)<40 or len(set(e[tr]))<2:
 out['status']='insufficient TRAIN';print(json.dumps(out));sys.exit(0)
out['status']='fit';arms={'TWIN':(np.zeros(len(t),bool),None),'oracle':(ready&e,None)}
for name,cols in [('joint',[0,1,2]),('signed',[0,1,2,3]),('abs',[0,1,2,4]),('both',list(range(5))),('lag',[0,1,2,5,6])]:
 f0=F[:,cols];sd=f0[tr].std(0);sd[sd==0]=1
 z=(f0-f0[tr].mean(0))/sd
 X=np.c_[np.ones(len(t)),z];V=X[tr];Z=e[tr]
 def loss(x):
  l=V@x
  return float(np.mean(np.logaddexp(0,l)-Z*l)+.05*x[1:]@x[1:]),V.T@(expit(l)-Z)/len(Z)+.1*np.r_[0,x[1:]]
 fit=minimize(loss,np.zeros(V.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-7
 pred=expit(X@fit.x);flip=ready&(pred>.5)

 arms[name]=(flip,pred)
for yr in (2020,2021):
 z=Y==np.datetime64(str(yr),'Y');us=z&ready
 if sum(us)<20 or len(set(e[us]))<2:
  out['years'][yr]['low_support']=True;continue
 for name,w in [('grid',z),('common',z&common)]:
  scores={};wt=np.where(y,50/sum(y&w),50/sum(~y&w))*w;b0=float(wt[~e].sum());g=np.where(e,wt,-wt)
  for k,(flip,pred) in arms.items():
   groups=[]; stats=[]
   for mo in np.unique(M[w]):
    q=w&(M==mo);stats.append([sum(q&flip&e&(y==v))-sum(q&flip&~e&(y==v)) for v in (0,1)]+[sum(q&(y==v)) for v in (0,1)])
    for d in (0,1):
     ix=np.flatnonzero(us&q&(b==d));n=int(sum(flip[ix]))
     if n:groups.append((ix,n))
   rg=np.random.default_rng(17)
   null=np.array([b0+sum(g[rg.choice(ix,n,replace=False)].sum() for ix,n in groups) for _ in range(4096)])
   rg=np.random.default_rng(42);C=np.array(stats);R=C[rg.integers(len(C),size=(4096,len(C)))].sum(1);R=R[np.all(R[:,2:]>0,axis=1)]
   ba=b0+float(g[flip].sum())
   scores[k]=dict(ba=ba,auc=float(roc_auc_score(e[us],pred[us])) if pred is not None else None,r=int(sum(w&flip&e)),h=int(sum(w&flip&~e)),
        q05=float(np.quantile(50*np.sum(R[:,:2]/R[:,2:],axis=1),.05)),null_ge=float(np.mean(null>=ba-1e-10)))
  out['years'][yr][name]=scores
print(json.dumps(out))
