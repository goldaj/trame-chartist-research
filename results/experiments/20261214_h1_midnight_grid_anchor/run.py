import numpy as np,sys,json,hashlib
from pathlib import Path
from sklearn.linear_model import LogisticRegression
f=Path(sys.argv[1]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
z=np.load(f);t=z['t']; assert (t<1640995200).all() and (t%3600==0).all()
O=t-3600; y=z['y'].astype(bool); p=z['cut']; prior=z['prior'];base=p>prior
A=(t<1546300800); B=(O>=1546300800)
def ba(q):return float(np.mean([(q[B& (y==v)]==v).mean() for v in (0,1)]))
def lg(p):
 p=np.clip(p,1e-6,1-1e-6)
 return np.log(p/(1-p))
def fit(x):
 m=(lg(p)-lg(prior))
 c=np.column_stack([m,x]);mu=c[A].mean(0);sd=c[A].std(0);sd[sd==0]=1
 cx=(c-mu)/sd
 model=LogisticRegression(C=1.,max_iter=250).fit(cx[A],y[A])
 # Shift CUT by learned contextual intercept alone, keeping input odds fixed.
 beta=model.coef_[0]/sd
 score=m+(model.intercept_[0]-beta@mu+x@beta[1:])/max(beta[0],1e-12)
 pred=score>0; change=(pred!=base)&B; repair=change&(base!=y); harm=change&(base==y)
 mon=O.astype('datetime64[s]').astype('datetime64[M]')
 rows=np.array([[sum(m&repair& (y==v))-sum(m&harm&(y==v)) for v in (0,1)]+[sum(m&(y==v)) for v in (0,1)] for d in np.unique(mon[B]) for m in [B&(mon==d)]])
 b=rows[np.random.default_rng(42).integers(0,len(rows),(4096,len(rows)))].sum(1)
 return dict(ba=ba(pred),changed=int(sum(change)),repairs=int(sum(repair)),harms=int(sum(harm)),p05_p95_pp=np.quantile(50*(b[:,:2]/b[:,2:]).sum(1),[.05,.95]).tolist(),slope=float(beta[0]))
out=dict(train=int(sum(A)),monitor=int(sum(B)),base=ba(base),intercept=fit(np.zeros((len(t),0))))
for center in (0,8,16):
 h=(O//3600-center)%24;x=np.column_stack([h>=21,h<3]).astype(float)
 out[str(center)]=dict(monitor_anchor=int(sum(B&x.any(1))),**fit(x))
print(json.dumps(out))
