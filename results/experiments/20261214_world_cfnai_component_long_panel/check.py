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

def table(w,ed,name,prefix):
 r=w[name].iter_rows(max_col=len(ed)+1,values_only=True)
 h=next(r)
 assert h[1:]==tuple(f'{prefix}{m.month}{m.year}' for d,m,a in ed)
 out={}
 for row in r:
  d=datetime.strptime(row[0],"%d-%b-%Y") if isinstance(row[0],str) else row[0]
  if d.year>=2022:break
  out[mk(d)]=row[1:]
 return out
from collections import defaultdict
freq=defaultdict(Counter)
p=None
for w,E,R in ((A,ea,ra),(B,eb,rb)):
 data=[table(w,E,n,s) for n,s in zip(('P&I','EU&H','C&H','SO&I'),('PI','EUH','CH','SOI'))]
 for i,(d,m,a) in enumerate(E):
  k=mk(m);v=R[k][i];comp=[q[k][i] for q in data]
  gap=abs(v-sum(comp))
  regime='2012–16' if d.year<=2016 else '2017–19' if d.year<=2019 else str(d.year)
  c=freq[regime];c['n']+=1;c['sum_nonexact']+=gap>=1e-10;c['sum_gt_001']+=gap>.01;c['gap_max']=max(c['gap_max'],gap)
  c['dominance_'+('production','employment','consumption','sales')[max(range(4),key=lambda j:abs(comp[j]))]]+=1
  c['employment_sign_opposed']+=comp[1]*v<0
  if p:
   kp,old,w0=p
   rev=R[kp][i]-w0;d0=[q[kp][i]-old[j] for j,q in enumerate(data)]
   g=abs(rev-sum(d0));c['revision_nonexact']+=g>=1e-10;c['revision_gt_001']+=g>.01;c['revision_gap_max']=max(c['revision_gap_max'],g)
   c['n_rev']+=1;c['opposite']+=min(d0)<0<max(d0)
   c['cancel_half']+=sum(map(abs,d0))>0 and abs(rev)<.5*sum(map(abs,d0))
   c['reconciled_cancel_half']+=g<=.01 and sum(map(abs,d0))>0 and abs(rev)<.5*sum(map(abs,d0))
   c['employment_rev_opposed']+=d0[1]*rev<0
  p=(k,comp,v)
print(json.dumps(freq,ensure_ascii=False))
