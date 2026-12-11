"""Locked H1-1337 residual Ridge; output aggregate scores only."""
from hashlib import sha256
from pathlib import Path
import json,sys
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.trame_parallel.h1_quote_refill_second_grid_features import PINS

def fit(x,train,y,base):
 a=x[train]; mu=a.mean(0); scale=np.maximum(a.std(0),.001)
 u=(a-mu)/scale;v=(x[~train]-mu)/scale
 coef=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y[train]-base[train])/len(u))
 return np.clip(base[~train]+.5*v@coef,0,1)

def score(correct,labels):
 return float(.5*(correct[labels].mean()+correct[~labels].mean())) if labels.any() and not labels.all() else None

def run(features):
 raw=features.read_bytes()
 files=json.loads(raw)
 assert len(files)==8 and {x["date"] for x in files}==set(PINS)
 f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
 d,ref=tr.hourly(Path("."),54);tt,yy,p,q=[d[k] for k in ("t","y","prior","cut")]
 h,v=read("H1",f,tr.H1);i=np.searchsorted(h,tt)
 assert len(tt)==43800 and max(tt)<tr.END and np.array_equal(h[i],tt) and np.array_equal(h[i-1],tt-tr.H1) and np.array_equal(yy,v[i,3]>v[i-1,3])
 rows=[]
 for group in files:
  date=group["date"]
  for origin,bylag in group["opportunities"]:
   t=origin+3600
   ix=np.searchsorted(tt,t)
   if ix<len(tt) and tt[ix]==t:
    assert tt[ix]-tr.H1==origin and origin%3600==0
    rows.append((ix,date,bylag))
 i=np.array([r[0] for r in rows]);days=np.array([r[1] for r in rows])
 train=days<"2021";y=yy[i].astype(bool);test=~train;base=q[i]
 assert len(set(i))==len(rows) and len(rows)<=160 and set(days)==set(PINS)
 assert tt[i[train]].max()<tt[i[test]].min()-tr.H1
 def x(lag,g,include):
  cols=[r[2][str(lag)][str(g)] for r in rows]
  mat=np.asarray([c["control"]+([c["delta"]] if include else []) for c in cols])
  expected={True:8,False:7}[include]
  assert mat.shape==(len(rows),expected) and np.all(np.isfinite(mat))
  return mat
 pp={"cut":base[test].copy(),"control":fit(x(300,30,False),train,y,base),
     "refill":fit(x(300,30,True),train,y,base),"lag":fit(x(10800,30,True),train,y,base),
     "control_5s":fit(x(300,5,False),train,y,base),"refill_5s":fit(x(300,5,True),train,y,base)}
 alt=y.copy();alt[test]=~alt[test]
 assert np.array_equal(pp["refill"],fit(x(300,30,True),train,alt,base))
 prior=p[i[test]];actual=y[test];ref_correct=(pp["cut"]>prior)==actual
 scores={}
 for name,v in pp.items():
  z=(v>prior)==actual;full=(q>p)==yy
  full[i[test]]=z
  result=dict(ba_matched=score(z,actual),ba_full=score(full,yy),corrected=int((z&~ref_correct).sum()),new_errors=int((~z&ref_correct).sum()),changes=int((z!=ref_correct).sum()))
  result["days"]={k:dict(n=int(ix.sum()),ba=score(z[ix],actual[ix])) for k in sorted(set(days[test])) if (ix:=days[test]==k).any()}
  scores[name]=result
 diag={}
 for lag in (300,10800):
  for g in (30,5):
   cs=[r[2][str(lag)][str(g)] for r in rows]
   n=np.sum([c["n"] for c in cs],axis=0);u=np.sum([c["u"] for c in cs],axis=0);rr=np.sum([c["r"] for c in cs],axis=0)
   diag[f"{lag}_{g}"]=dict(n=n.tolist(),u=u.tolist(),r=rr.tolist(),bounds=[[ri/ni,(ri+ui)/ni] if ni else [None,None] for ni,ui,ri in zip(n,u,rr)],origins_no_resolved=sum(any(a==b for a,b in zip(c["n"],c["u"])) for c in cs))
 return dict(pins=PINS,cut_sha256=ref,h1_sha256=tr.SOURCE,features_sha256=sha256(raw).hexdigest(),
             missing=160-len(rows),train=int(train.sum()),test=int(test.sum()),scores=scores,diagnostics=diag)
if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True,allow_nan=False))
