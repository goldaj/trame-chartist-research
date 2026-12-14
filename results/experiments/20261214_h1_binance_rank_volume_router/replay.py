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
    out[k//1000]=(np.log(float(row[4])/float(row[1])),float(row[5]))
 return out
btc=read(sys.argv[1:2],'BTCUSDT',24);eth=read(sys.argv[2:4],'ETHUSDT',24,sys.argv[5]);peg=read(sys.argv[4:5],'ETHBTC',24)


from scipy.special import expit,logit
from scipy.optimize import minimize
f=Path(sys.argv[6]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (np.diff(t)>0).all()
O=t-3600;y=z['y'].astype(bool);p=z['cut'];prior=z['prior'];b=p>prior


X=[];C=[];I=[];s0=[];s7=[];loc=[]
K=sorted(btc.keys()&eth.keys()&peg.keys())
Q={k:[eth[k][0]-btc[k][0],peg[k][0],eth[k][1],peg[k][1]] for k in K}
warmvol=np.array([v[2:] for k,v in sorted(Q.items()) if k<1609459200])
u0,u1=[np.sort(warmvol[:,j]) for j in [0,1]]
assert (warmvol>0).all()
def shape(a):
 s=np.sign(np.where(abs(a)>1e-12,a,0.));return [float(s.mean()),float(a.sum()/abs(a).sum()) if abs(a).sum()>1e-10 else 0.]
def ratio(x,y):
 return float(np.mean(np.searchsorted(u1,y,side='right')/len(u1)-np.searchsorted(u0,x,side='right')/len(u0)))
for j,o in enumerate(O):
 v=int(o)-7200
 ts=range(v-47*3600,v+3600,3600)
 if any(k not in Q for k in ts):continue
 a,u,e,n=np.array([Q[k] for k in ts]).T
 I.append(j);X.append(np.r_[shape(a[-6:]),shape(a[-24:])]);C.append(np.r_[shape(u[-6:]),shape(u[-24:])])
 s0.append(ratio(e[-24:],n[-24:]));s7.append(ratio(e[:24],n[:24]))
 loc.append(float(np.mean(n[24:,None]>=n[None,:24])-np.mean(e[24:,None]>=e[None,:24])))
I=np.array(I);tr=t[I]<1609459200;mo=O[I]>=1609459200;mons=O>=1609459200
assert tr.sum()+mo.sum()<=len(I)
off=logit(np.clip(p,1e-10,1-1e-10));month=O.astype('datetime64[s]').astype('datetime64[M]')
def metrics(prob,w):
 q=prob>prior;d=b!=q;fix=d&(b!=y);breaks=d&(b==y)
 cnt=lambda a:np.array([np.sum(w&a&(y==c)) for c in [0,1]])
 den=cnt(np.ones(len(t),bool));cb=cnt(q==y)
 B=np.array([[np.sum(m&(y==c)&fix)-np.sum(m&(y==c)&breaks) for c in [0,1]]+[np.sum(m&(y==c)) for c in [0,1]] for k in np.unique(month[w]) for m in [w&(month==k)]])
 a=B[np.random.default_rng(42).integers(0,len(B),(4096,len(B)))].sum(1)
 return dict(ba=float((cb/den).mean()),brier=float(np.square(prob[w]-y[w]).mean()),repairs=int((w&fix).sum()),harms=int((w&breaks).sum()),min95=float(np.quantile(50*(a[:,:2]/a[:,2:]).sum(1),.05)))
w={'both':mons}
out=dict(train=int(tr.sum()),monitor=int(mons.sum()),matched=int(mo.sum()),base={k:metrics(p,g) for k,g in w.items()},arms={},pins=pins)

S0=np.array(s0);S7=np.array(s7);threshold=float(np.median(S0[tr]))
models=[]
for Z in [X,C]:
 Z=np.array(Z);u=Z[tr].mean(0);v=Z[tr].std(0)
 keep=np.ptp(Z[tr],axis=0)>0;assert keep.any();Z=(Z[:,keep]-u[keep])/v[keep]
 T=Z[tr];P=off[I[tr]];Y=y[I[tr]]
 def loss(c):
  l=P+T@c
  return float(np.mean(np.logaddexp(0,l)-Y*l)+.03*(c@c)),T.T@(expit(l)-Y)/len(Y)+.06*c
 fit=minimize(loss,np.zeros(Z.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-6
 models.append(Z@fit.x)
im,na=models
fresh=S0>=threshold;lag=S7>=threshold
L=np.array(loc);L0=float(np.median(L[tr]));local=L>=L0;out['local_threshold']=L0
out['threshold']=threshold
out['gate_activations']={k:[int(np.sum(mask[I]&mo&sel)) for sel in [fresh,lag,local]] for k,mask in w.items()}
for name,delta in [('implied',im),('native',na),('equal',(im+na)/2),('fresh',np.where(fresh,na,im)),('reverse',np.where(fresh,im,na)),('lag',np.where(lag,na,im)),('local',np.where(local,na,im))]:
 prob=p.copy();prob[I[mo]]=expit(off[I[mo]]+delta[mo])
 out['arms'][name]={k:metrics(prob,g) for k,g in w.items()}
out['between_models_decisions']=int(np.sum((expit(off[I[mo]]+im[mo])>prior[I[mo]])!=(expit(off[I[mo]]+na[mo])>prior[I[mo]])))
print(json.dumps(out))


