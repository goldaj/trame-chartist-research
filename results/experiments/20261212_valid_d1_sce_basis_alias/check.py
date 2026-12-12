import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from scipy.special import expit,logit
import base
assert sha256(Path(base.__file__).read_bytes()).hexdigest()=="1dc086eec494889fce4c5fe469b8d6e012202ca513716ef244473b3809883601"
A,M=base.market(); e,v,s=base.survey();D=86400
p=Path("daily39/private_predictions.npz")
assert sha256(p.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
with np.load(p,allow_pickle=False) as f:t,y,pri,q=[f[w] for w in ("t","y","prior","additive")]
start,end=base.day("2020-01-01"),base.day("2021-12-06");o=t-D
tr=t<start-20*D;te=(o>=start)&(o<end)
kr,ir,X=base.select(o[tr],A,M,e,v,s)
kv,iv,U=base.select(o[te],A,M,e,v,s)
ytr=y[tr][kr];yy=y[te][kv]; prior=pri[te][kv];T=q[te][kv]
assert (len(ytr),len(yy))==(1001,705) and len(set(iv))==24
raw=lambda X,idx:np.c_[X[1][:,0],v[idx],X[1][:,1:]]
spr=lambda X:np.c_[X[1][:,0],X[2]]
a,b,aa,bb=raw(X,ir),spr(X),raw(U,iv),spr(U)
for u,t0 in [(a,b),(aa,bb)]:
 np.testing.assert_allclose(u[:,0]-u[:,1],t0[:,1],rtol=0,atol=1e-14)
 np.testing.assert_array_equal(u[:,2:],t0[:,2:])
cond=[];res={}
def fit(x,u,whiten):
 if whiten:
    m=x.mean(0);C=(x-m).T@(x-m)/len(x)
    w,R=np.linalg.eigh(C);cond.append(float(w.max()/w.min()))
    assert w.min()>1e-8 and cond[-1]<1e6
    W=R/np.sqrt(w)
    z=(x-m)@W; zz=(u-m)@W
    np.testing.assert_allclose(z.T@z/len(z),np.eye(z.shape[1]),atol=1e-10)
 else:
    sc=StandardScaler().fit(x);z=sc.transform(x);zz=sc.transform(u)
 lr=LogisticRegression(C=.1,max_iter=500,tol=1e-12).fit(z,ytr)
 h=lr.decision_function(zz)-lr.intercept_[0]
 return h,expit(logit(T)+.25*np.clip(h,-1,1))
for w in (False,True):
 for n,x,u in [("raw",a,aa),("spread",b,bb),("nominal_only",X[1],U[1]),("net_only",X[2],U[2])]:
    res["w" if w else "s",n]=fit(x,u,w)
def compare(t):
 a,b=res[t,"raw"],res[t,"spread"]
 return [float(np.max(abs(a[0]-b[0]))),float(np.max(abs(a[1]-b[1]))),int(sum((a[1]>prior)!=(b[1]>prior)))]
assert abs(base.metric(yy,res["s","net_only"][1],prior)[0]-.516790650835675)<1e-12
assert compare("w")[1]<2e-6 and compare("w")[2]==0
print(json.dumps(dict(n=len(yy),base=base.metric(yy,T,prior),condition=cond,
    pairs={t:compare(t) for t in ("s","w")},
    scores={"_".join(k):base.metric(yy,p[1],prior) for k,p in res.items()})))
