import sys,csv,hashlib,io,json,zipfile
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
R=Path(sys.argv[1]); A=1609459200; C=1625097600; E=1640995200; H=3600
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
F=R/'exotic54/private_predictions.npz';assert digest(F)=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
z=np.load(F); t=z['t']; assert (t<E).all() and (np.diff(t)>0).all() and (t%H==0).all()
y=z['y'].astype(bool); p=z['cut']; prior=z['prior']; O=t-H; cut=p>prior
path=R/'perpdistance_sources'
mf=path/'perpdistance-pins-2021.json'; assert digest(mf)=='b530cd896c770da9f2f05c32e16f64acc9e13472f1d3bf116a65d58f9d7a612a'
pins=json.loads(mf.read_text());assert len(pins)==24
D={'markPriceKlines':{},'indexPriceKlines':{}}; broken=0
for item in pins:
 key=item['key']; kind=key.split('-')[0]; f=path/(key+'.zip')
 assert digest(f)==item['sha256']
 with zipfile.ZipFile(f) as arc:
  n=0
  for r in csv.reader(io.TextIOWrapper(arc.open(arc.namelist()[0]))):
   if r[0]=='open_time':continue
   n+=1;k=int(r[0]); end=int(r[6]); cl=float(r[4])
   if not (A*1000<=k<E*1000 and k%(H*1000)==0 and end-k==H*1000-1 and cl>0):
    broken+=1;continue
   k=k//1000+H;assert k not in D[kind];D[kind][k]=cl
  assert n==item['rows']
mark=D['markPriceKlines'];index=D['indexPriceKlines']; spread={k:np.log(mark[k]/index[k]) for k in mark.keys()&index.keys()}
def logit(q):q=np.clip(q,1e-8,1-1e-8);return np.log(q/(1-q))
def run(s):
 k=int(s[-1]); n=0
 for a in s[::-1]:
  if a!=k:break
  n+=1
 return k*n
ii=[]; features=[]
for i,o in enumerate(O):
 if o<A+7*H:continue
 ids=np.arange(o-6*H,o,H);assert len(ids)==6 and ids[-1]==o-H
 if not all(j in spread for j in ids):continue
 v=np.array([spread[j] for j in ids]); signs=np.sign(v).astype(int); perm=np.r_[np.random.default_rng(int(o//H)+141035).permutation(signs[:-1]),signs[-1]]
 features.append([logit(p[i])-logit(prior[i]),v[-1],float((signs>0).mean()),run(signs),run(perm)])
 ii.append(i)
I=np.array(ii);X=np.array(features)
train=t[I]<C; test=O[I]>=C; mon=O>=C; cov=np.isin(O[mon],O[I][test])
Y=y[mon]; T=cut[mon]; V=O[mon]
assert sum(train)>3500 and len(Y)>4250 and sum(test)==sum(cov)
def ba(q,a):return sum(float(np.mean(q[a==c]==c)) for c in (0,1))/2
preds={}; conf={}
for name,cols in [('orderless',[0,1,2]),('observed',[0,1,2,3]),('permuted',[0,1,2,4])]:
 W=X[:,cols]; sc=StandardScaler().fit(W[train]); model=LogisticRegression(C=.1,max_iter=150).fit(sc.transform(W[train]),y[I][train])
 res=model.predict_proba(sc.transform(W[test]))[:,1]
 pred=T.copy();pred[cov]=res>.5;preds[name]=pred
 conf[name]=dict(matched=ba(pred[cov],Y[cov]),all=ba(pred,Y),brier=float(np.square(res-Y[cov]).mean()),repair=int(sum((pred==Y)&(T!=Y))),harm=int(sum((pred!=Y)&(T==Y))))
M=V.astype('datetime64[s]').astype('datetime64[M]')
groups=[np.flatnonzero(M==m) for m in np.unique(M)]; rng=np.random.default_rng(141035); ds=[]
for d in rng.integers(len(groups),size=(4096,len(groups))):
 i=np.concatenate([groups[g] for g in d]);q=Y[i]; scores={k:ba(v[i],q) for k,v in preds.items()};b=ba(T[i],q)
 ds.append([scores['observed']-b,scores['observed']-scores['orderless'],scores['observed']-scores['permuted']])
print(json.dumps(dict(train=int(sum(train)),matched=int(sum(cov)),monitor=len(Y),broken=broken,ref_matched=ba(T[cov],Y[cov]),ref_all=ba(T,Y),ref_brier=float(np.square(p[mon][cov]-Y[cov]).mean()),features_changed=int(sum(X[test,3]!=X[test,4])),arms=conf,ci05=np.quantile(ds,.05,axis=0).tolist(),ci95=np.quantile(ds,.95,axis=0).tolist(),manifest=digest(mf))))
