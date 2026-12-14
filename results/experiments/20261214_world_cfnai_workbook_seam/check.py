import sys,json,hashlib
from pathlib import Path
from datetime import datetime
from collections import Counter
import openpyxl
files=list(map(Path,sys.argv[1:]));assert len(files)==2
PIN=["909f5ad8b96a0b2f6d2d0749299d3cd9935df7e4c6d4b5837cfe61a66cb48deb","6fcfff4b93ccf9699f0ce5180cf584e870d92596e764e60420a53aa007957afd"]
def parse(f,pin,mn,mx):
 assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
 w=openpyxl.load_workbook(f,read_only=True,data_only=True)
 E=list(w['release_dates'].iter_rows(min_row=mn,max_row=mx,max_col=3,values_only=True))
 assert all(d.year<2022 for d,m,a in E)
 R=w['cfnai_realtime'].iter_rows(max_col=len(E)*2+1,values_only=True)
 H=next(R)[1::2]
 assert H==tuple(f'CF{m.month}{m.year}' for d,m,a in E)
 rows={}
 for r in R:
  t=datetime.strptime(r[0],"%d-%b-%Y") if isinstance(r[0],str) else r[0]
  if t.year>=2022:break
  rows[(t.year,t.month)]=r[1::2]
 return w,E,rows
A,ea,ra=parse(files[0],PIN[0],18,101)
B,eb,rb=parse(files[1],PIN[1],19,53)
assert len(ea)==84 and len(eb)==35
assert next(B['release_dates'].iter_rows(min_row=18,max_row=18,max_col=3,values_only=True))==ea[-1]
all_e=ea+eb
mk=lambda m:(m.year,m.month)
ordinal=[12*m.year+m.month for d,m,a in all_e]
assert all(b-a==1 for a,b in zip(ordinal,ordinal[1:]))
out=Counter();groups=Counter();p=None
for E,R in ((ea,ra),(eb,rb)):
 for i,(d,m,a) in enumerate(E):
  k=mk(m);v=R[k][i];assert v is not None
  groups[d.year]+=1;out['calc_lag_max']=max(out['calc_lag_max'],(d-a).days)
  if p:
   kp,old=p;new=R[kp][i];assert new is not None
   out['pairs']+=1
   out['sign_flips']+=((new>0)!=(old>0))
   out['abs_rev_gt_010']+=abs(new-old)>.10
   if i==0:out['seam_abs_revision']=abs(new-old);out['seam_sign_flip']=((new>0)!=(old>0))
  p=(k,v)
print(json.dumps(dict(n=len(all_e),by_year=groups,stats=out)))
