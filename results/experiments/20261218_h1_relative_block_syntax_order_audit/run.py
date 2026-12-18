"""Frozen replay to audit tied-block canonicalization in the H1 bag."""
import hashlib, itertools, json, sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler

root, bank=map(Path,sys.argv[1:3])
def sha(p):
 with open(p,"rb") as f: return hashlib.file_digest(f,"sha256").hexdigest()
bank_hash=sha(bank)
assert bank_hash=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
at=lambda yr:int(np.datetime64(f"{yr}-01-01","s").astype(int))
parts=[]; files={}
for yr in range(2017,2022):
 p=root/"input"/f"BTCUSD_bitstamp_1min_{yr}.csv.gz"
 files[p.name]=sha(p)
 a=pd.read_csv(p,usecols=["datetime_utc","close"])
 ts=pd.to_datetime(a.pop("datetime_utc"),utc=True).astype("int64").to_numpy()//10**9
 assert (np.diff(ts)>0).all() and at(yr)<=ts[0]<=ts[-1]<at(yr+1)
 parts.append(a.close.set_axis(ts))
cl=pd.concat(parts)
assert cl.index.is_unique
with np.load(bank,allow_pickle=False) as z:t,y,cut,prior=(z[k] for k in ("t","y","cut","prior"))
assert (t%3600==0).all() and t.max()<at(2022)
grid=(t-3660)[:,None]+np.arange(-3600,1,120)
C=cl.reindex(grid.ravel()).to_numpy().reshape(-1,31)
valid=np.isfinite(C).all(1)&(C>0).all(1)
t,y,cut,prior,C=(a[valid] for a in (t,y,cut,prior,C))
tr=t<at(2020); te=~tr
target=cl.reindex(t[te]-60).to_numpy()
assert np.isfinite(target).all() and np.array_equal(target>C[te,-1],y[te])
r=np.diff(np.log(C),axis=1)
r=r.reshape(-1,5,6)
den=np.maximum(np.abs(r).sum((1,2)),1e-12)
def blocks(r, den):
 return np.stack((r.sum(2),np.abs(r).sum(2),r[:,:,:3].sum(2)-r[:,:,3:].sum(2)),axis=2)/den[:,None,None]
def syntax(a):
 return np.c_[np.sign(np.diff(a[:,:,0],axis=1)),np.sign(np.diff(a[:,:,1],axis=1)),np.sign(a[:,:,2])]
a=blocks(r,den)
def bag(a,canonical):
 ids=(np.lexsort((a[:,:,2],a[:,:,1],a[:,:,0]),axis=1) if canonical
      else np.argsort(a[:,:,0],axis=1,kind="stable"))
 return np.take_along_axis(a,ids[:,:,None],axis=1)
old=bag(a,False); fixed=bag(a,True)
ties=((old[:,1:,0]==old[:,:-1,0])&(old[:,1:,1:]!=old[:,:-1,1:]).any(axis=2)).any(axis=1)
changed=(old!=fixed).any(axis=(1,2))
assert not (changed&~ties).any()
toy=np.array([[[0,.25,0],[0,0,0],[3,3,3],[-2,2,-2],[1,1,1]]])
swap=toy[:,[1,0,2,3,4]]
assert not np.array_equal(bag(toy,False),bag(swap,False))
assert np.array_equal(bag(toy,True),bag(swap,True))
assert np.array_equal(bag(a[:,[2,0,4,1,3]],True),fixed)
def static(a):
 return np.c_[a.reshape(-1,15),r.sum((1,2)),den]
order=syntax(a)
reversed_order=syntax(a[:,::-1])
perm=np.argsort(np.random.default_rng(28711).random(a.shape[:2]),axis=1)
control=syntax(np.take_along_axis(a,perm[:,:,None],axis=1))
assert order.shape==(len(a),13) and not syntax(np.zeros((1,5,3))).any()
assert (int(tr.sum()),int(te.sum()))==(26277,17520)
def logit(x):
 p=np.clip(x,1e-6,1-1e-6); return np.log(p/(1-p))
offset=logit(cut)-logit(prior)
def fit(X):
 x=StandardScaler().fit(X[tr]).transform(X)
 x=np.c_[np.ones(len(x)),x]
 U=x[tr];Y=y[tr];o=offset[tr]
 def eval(w):
  l=o+U@w
  return (np.mean(np.logaddexp(0,l)-Y*l)+.0015*(w[1:]@w[1:]), U.T@(expit(l)-Y)/len(Y)+.003*np.r_[0,w[1:]])
 opt=minimize(eval,np.zeros(x.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12})
 assert opt.success, opt.message
 return offset[te]+x[te]@opt.x>0
Y=y[te];tm=t[te];base=cut[te]>prior[te]
def ba(p,q):
 return 50*(np.mean(p[q])+np.mean(~p[~q]))
def assess(p):
 return dict(ba=ba(p,Y),by_year={yr:ba(p[(tm>=at(yr))&(tm<at(yr+1))],Y[(tm>=at(yr))&(tm<at(yr+1))]) for yr in (2020,2021)},
  flips=int((p!=base).sum()),repairs=int(((p==Y)&(base!=Y)).sum()),harms=int(((p!=Y)&(base==Y)).sum()))
def paired_lower(p):
 weeks=(tm-tm[0])//604800
 n=int(weeks.max())+1
 cells=np.array([np.bincount(weeks,weights=w,minlength=n) for w in
   [Y,~Y,(p.astype(int)-base)*Y,(base.astype(int)-p)*(~Y)]])
 sample=np.random.default_rng(28712).integers(0,n,(2000,n))
 yp,yn,dp,dn=cells[:,sample].sum(axis=2)
 return float(np.quantile(50*(dp/yp+dn/yn),.05))
def predictions(st):
 return {"CUT":base,"static":fit(st),"ordered":fit(np.c_[st,order]),"reversed":fit(np.c_[st,reversed_order]),"permuted":fit(np.c_[st,control])}
p0=predictions(static(old))
p1=predictions(static(fixed)) if changed.any() else p0
out={k:{**assess(p1[k]),"paired_lower95_pp":paired_lower(p1[k]),
        "old_ba":ba(p0[k],Y),"changed_decisions":int((p1[k]!=p0[k]).sum())} for k in p0}
coh={"TRAIN":tr,"2020":(t>=at(2020))&(t<at(2021)),"2021":t>=at(2021)}
audit={k:dict(n=int(v.sum()), susceptible=int((v&ties).sum()), changed=int((v&changed).sum())) for k,v in coh.items()}
p=np.array(list(itertools.permutations(range(1,6))))
signatures=syntax(np.repeat(p[:,:,None],3,axis=2))
unique,counts=np.unique(signatures,axis=0,return_counts=True)
assert len(unique)==16 and counts.max()==16
print(json.dumps(dict(train=int(tr.sum()),monitor=int(te.sum()),monitor_labels_match=True,bank_sha256=bank_hash,input_sha256=files,tie_audit=audit,synthetic=dict(permutations=len(p),sign_patterns=len(unique),largest_pattern=int(counts.max())),results=out),indent=2))
