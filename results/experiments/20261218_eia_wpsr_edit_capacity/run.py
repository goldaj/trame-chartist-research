"""Bounded EIA date-window repair oracle, not a forecaster."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
from fractions import Fraction
d="2020-01-03 2020-01-08 2020-01-15 2020-01-23 2020-01-29 2020-02-05 2020-02-12 2020-02-20 2020-02-26 2020-03-04 2020-03-11 2020-03-18 2020-03-25 2020-04-01 2020-04-08 2020-04-15 2020-04-22 2020-04-29 2020-05-06 2020-05-13 2020-05-20 2020-05-28 2020-06-03 2020-06-10 2020-06-17 2020-06-24 2020-07-01 2020-07-08 2020-07-15 2020-07-22 2020-07-29 2020-08-05 2020-08-12 2020-08-19 2020-08-26 2020-09-02 2020-09-10 2020-09-16 2020-09-23 2020-09-30 2020-10-07 2020-10-15 2020-10-21 2020-10-28 2020-11-04 2020-11-12 2020-11-18 2020-11-25 2020-12-02 2020-12-09 2020-12-16 2020-12-23 2020-12-30 2021-01-06 2021-01-13 2021-01-22 2021-01-27 2021-02-03 2021-02-10 2021-02-18 2021-02-24 2021-03-03 2021-03-10 2021-03-17 2021-03-24 2021-03-31 2021-04-07 2021-04-14 2021-04-21 2021-04-28 2021-05-05 2021-05-12 2021-05-19 2021-05-26 2021-06-03 2021-06-09 2021-06-16 2021-06-23 2021-06-30 2021-07-08 2021-07-14 2021-07-21 2021-07-28 2021-08-04 2021-08-11 2021-08-18 2021-08-25 2021-09-01 2021-09-09 2021-09-15 2021-09-22 2021-09-29 2021-10-06 2021-10-14 2021-10-20 2021-10-27 2021-11-03 2021-11-10 2021-11-17 2021-11-24 2021-12-01 2021-12-08 2021-12-15 2021-12-22 2021-12-29".split()
D=np.array(d,dtype="datetime64[D]").astype("int64")*86400
assert len(d)==len(set(d))==105
start=D+30*3600
assert np.all((start-1)//86400 > D//86400)
at=lambda yr:int(np.datetime64(f"{yr}-01-01","s").astype(int))
paths=map(Path,sys.argv[1:3])
allrows={}
for h,expected,field,p,wins in zip((1,24),(17520,731),("cut","additive"),paths,((6,24),(24,))):
 with np.load(p,allow_pickle=False) as z:
  t=z["t"]
  assert t.max()<at(2022)
  if h==1:
   assert hashlib.file_digest(open(p,"rb"),"sha256").hexdigest()=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
  else:
   hh=hashlib.sha256()
   for k in z.files:hh.update(k.encode());hh.update(z[k].tobytes())
   assert hh.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
  keep=t>=at(2020)
  t,Y,pred=t[keep],z["y"][keep].astype(bool),z[field][keep]>z["prior"][keep]
 assert len(t)==expected and (t%(3600*h)==0).all()
 origin=t-3600*h
 y1=int(Y.sum());y0=int((~Y).sum())
 good1=int((pred&Y).sum());good0=int((~pred&~Y).sum())
 base=50*(Fraction(good1,y1)+Fraction(good0,y0))
 rows={}
 for span in wins:
  for shift in (0,48):
   s=start+shift*3600
   A=(origin[:,None]>=s)&(origin[:,None]<s+span*3600)
   assert not (A&(origin[:,None]//86400==D//86400)).any()
   M=np.any(A,axis=1);R=M&(pred!=Y)
   n1=int((R&Y).sum());n0=int((R&~Y).sum())
   cap=base+50*(Fraction(n1,y1)+Fraction(n0,y0))
   exact=(pred|R)&~(R&~Y)
   assert cap==50*(Fraction(int((exact&Y).sum()),y1)+Fraction(int((~exact&~Y).sum()),y0))
   rows[f"{span}h_shift{shift}"]=dict(covered=int(M.sum()),repairs_up=n1,repairs_down=n0,cap=float(cap))
 allrows[f"H{h}"]=dict(n=len(t),p=y1,nneg=y0,baseline=float(base),rows=rows)
print(json.dumps(allrows,indent=2))
