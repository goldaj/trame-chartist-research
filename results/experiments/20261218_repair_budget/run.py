"""Noncausal edit budgets and causal disagreement corrections, with frozen BTC banks."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit,logit
root=Path(sys.argv[1])
clock=lambda y:np.datetime64(f"{y}-01-01","s").astype("int64")
specs=[("H1","exotic115","cut",("hour","whole","min1","min5","only_shape","only_h1","min15")),
       ("J1","daily39","additive",("daily","compass","price","volume","twin","delayed","lean"))]
def eval_one(h,sub,key,names):
 p=root/sub/"private_predictions.npz"
 with np.load(p) as z:
  dig=hashlib.sha256()
  for k in z.files:dig.update(k.encode());dig.update(z[k].tobytes())
  if h=="H1":assert hashlib.sha256(p.read_bytes()).hexdigest()=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
  else:assert dig.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
  t,y,pr,base=(z[k].copy() for k in ("t","y","prior",key))
  V=np.stack([z[k] for k in names],axis=1)
 assert t.max()<clock(2022)
 y=y.astype(bool);tr=t<clock(2020);mo=~tr
 lg=lambda p:logit(np.clip(p,1e-8,1-1e-8))
 M=lg(base)-lg(pr);X=lg(V)-lg(pr)[:,None]
 pred=M>0;assert np.array_equal(pred,base>pr)
 selected=[];seen={pred[tr].tobytes()}
 for j in range(len(names)):
  v=(X[tr,j]>0).tobytes()
  if v not in seen and np.unique(X[tr,j]>0).size>1:selected.append(j);seen.add(v)
 assert len(selected)>=2
 X=X[:,selected];hard=X>0
 k=hard.shape[1];lower=np.quantile(X,.25,axis=1);upper=np.quantile(X,.75,axis=1)
 direction=np.mean(hard,axis=1)-.5
 # Width alone carries no sign; its interaction tests whether uncertain
 # committees should attenuate the CUT/TWIN margin.
 width=np.log1p(upper-lower)
 data={"spread":np.c_[M*width],
       "spread_and_vote":np.c_[M*width,direction],
       "vote_only":np.c_[direction]}
 frozen={}
 for name,F in data.items():
  cent=F[tr].mean(0);sd=F[tr].std(0);A=(F-cent)/np.maximum(sd,1e-12)
  def obj(beta):
   z=M[tr]+A[tr]@beta
   return float(np.mean(np.logaddexp(0,z)-y[tr]*z)+.05*beta@beta),A[tr].T@(expit(z)-y[tr])/tr.sum()+.1*beta
  fit=minimize(obj,np.zeros(A.shape[1]),jac=True,method="BFGS")
  assert fit.success
  frozen[name]=(M+A@fit.x)>0
 def summary(g):
  truth=y[g];base=pred[g];err=base!=truth
  w=np.where(truth,.5/truth.sum(),.5/(~truth).sum())
  score=float(w@(base==truth))
  never=err&np.all(hard[g]==base[:,None],axis=1)
  s=np.sort(w[err])[::-1];p=np.searchsorted(np.cumsum(s),max(0.,.60-score),side="left")+1 if score<.60 else 0
  b={}; gap=.60-score
  for frac in (.10,.05,.02):
   n=int(np.floor(frac*len(base)))
   gains=[]
   ep,en=int(np.sum(err&truth)),int(np.sum(err&~truth))
   cp,cn=int(np.sum(~err&truth)),int(np.sum(~err&~truth))
   wp,wn=.5/truth.sum(),.5/(~truth).sum()
   for npos in range(max(0,n-int((~truth).sum())),min(n,int(truth.sum()))+1):
    nn=n-npos
    lp,hp=max(0,npos-cp),min(npos,ep)
    ln,hn=max(0,nn-cn),min(nn,en)
    if lp>hp or ln>hn:continue
    need=(gap+wp*npos+wn*nn)*.5
    remain=need-(wp*lp+wn*ln)
    moves=[(wp,hp-lp),(wn,hn-ln)]
    moves.sort(reverse=True)
    rep=lp+ln
    for w0,maxadd in moves:
     extra=min(maxadd,max(0,int(np.ceil(remain/w0-1e-10))))
     remain-=extra*w0;rep+=extra
    if remain<=1e-12:gains.append(rep)
   b[str(frac)]=[n,min(gains) if gains else None]
  _,ix=np.unique(t[g]//(86400 if h=="H1" else 7*86400),return_inverse=True)
  den=np.stack([np.bincount(ix,weights=truth==cls) for cls in (True,False)])
  draws=np.random.default_rng(2026121803).integers(0,den.shape[1],size=(1200,den.shape[1]))
  def score_model(yhat):
   delta=(yhat==truth).astype(int)-(base==truth)
   counts=np.stack([np.bincount(ix,weights=delta*(truth==cls)) for cls in (True,False)])
   ci=np.quantile((counts[:,draws].sum(2)/den[:,draws].sum(2)).mean(0),[.025,.975])
   return dict(ba=float(w@(yhat==truth)),delta_ci=ci.tolist(),repairs=int((err&(yhat!=base)).sum()),
             harms=int((~err&(yhat!=base)).sum()),shared_error_repairs=int((never&(yhat!=base)).sum()))
  out={name:score_model(p[g]) for name,p in frozen.items()}
  return dict(n=len(base),baseline=score,oracle_minimum_perfect_edits=int(p),shared_errors=int(never.sum()),
         best_case_precision_budgets=b,models=out)
 return dict(names=[names[j] for j in selected],monitor=summary(mo),
   years=[summary((t>=clock(y))&(t<clock(y+1))) for y in [2020,2021]])
print(json.dumps({h:eval_one(h,s,k,nm) for h,s,k,nm in specs},indent=2))
