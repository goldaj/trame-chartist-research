import sys,hashlib,json
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
root=Path(sys.argv[1])
end=1640995200; cap=1546300800
def read(f,s,step,key):
 assert hashlib.sha256(f.read_bytes()).hexdigest()==s
 z=np.load(f); t=z['t']
 assert np.all(t<end) and np.all(t%step==0) and np.all(np.diff(t)>0)
 return t,z[key]>z['prior'],z['y'].astype(bool)
ht,H,h=read(root/'exotic54/private_predictions.npz','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546',3600,'cut')
tt,Q,y=read(root/'daily39/private_predictions.npz','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383',86400,'additive')
def find(t,o):
 u=np.arange(o-86400,o,3600); j=np.searchsorted(t,u)
 if np.any(j>=len(t)) or not np.array_equal(t[j],u):return None
 assert np.max(t[j])==o-3600
 return j
assert find(np.arange(0,86400,3600),86400)[-1]==23
assert find(np.r_[np.arange(0,36000,3600),np.arange(39600,90000,3600)],86400) is None
def blocks(s):
 return [(np.abs(b).mean(),b.mean(),np.mean((b[1:]==b[:-1])&(b[1:]!=0))) for b in s.reshape(4,6)]
F=[];I=[]
for i,t in enumerate(tt):
 o=int(t)-86400;j=find(ht,o)
 if j is None:continue
 r,c=h[j],H[j]; err=r.astype(int)-c.astype(int)
 basic=np.r_[r.reshape(4,6).mean(1),c.reshape(4,6).mean(1)]
 shuffled=err[np.random.default_rng(o//86400+41).permutation(24)]
 F.append(np.r_[basic,np.array(blocks(err)).ravel(),np.array(blocks(shuffled)).ravel()]);I.append(i)
I=np.array(I);F=np.array(F); train=tt[I]<cap; test=tt[I]-86400>=cap
assert not np.any(train&test)
l=y[I][test];q=Q[I][test]
def ba(p):return sum(float(np.mean(p[l==v]==v)) for v in (False,True))/2
out=dict(n=int(test.sum()),fit=int(train.sum()),base=ba(q),global_ref=float(sum(np.mean(Q[y==v]==v) for v in (0,1))/2),arms={})
for name,cols in (('simple',list(range(8))),('ordered',list(range(20))),('shuffled',list(range(8))+list(range(20,32)))):
 X=F[:,cols]; sc=StandardScaler().fit(X[train])
 m=LogisticRegression(C=1,max_iter=500,tol=1e-8).fit(sc.transform(X[train]),y[I][train])
 pp=m.predict_proba(sc.transform(X[test]))[:,1];p=pp>.5
 out['arms'][name]=dict(ba=ba(p),rep=int(sum((p==l)&(q!=l))),harm=int(sum((p!=l)&(q==l))),brier=float(np.mean((pp-l)**2)))
print(json.dumps(out))
