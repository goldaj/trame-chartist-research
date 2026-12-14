import hashlib,sys,json
from collections import Counter
from pathlib import Path
from datetime import datetime
import openpyxl
f=Path(sys.argv[1])
assert hashlib.sha256(f.read_bytes()).hexdigest()=="6fcfff4b93ccf9699f0ce5180cf584e870d92596e764e60420a53aa007957afd"
w=openpyxl.load_workbook(f,read_only=True,data_only=True)
ed=list(w["release_dates"].iter_rows(min_row=19,max_row=53,max_col=3,values_only=True))
assert len(ed)==35 and all(d.year<2022 for d,_,_ in ed)
def tab(n,prefix,step):
 rr=w[n].iter_rows(max_col=1+35*step,values_only=True)
 H=next(rr)[1::step]
 assert tuple(f'{prefix}{m.month}{m.year}' for _,m,_ in ed)==tuple(H)
 out={}
 for r in rr:
  t=datetime.strptime(r[0],"%d-%b-%Y") if isinstance(r[0],str) else r[0]
  if t.year>=2022:break
  out[(t.year,t.month)]=r[1::step]
 return out
M=tab("cfnai_realtime","CF",2);D=tab("Diffusion","DIFF",1)
N=("P&I","EU&H","C&H","SO&I")
A=[tab(n,p,1) for n,p in zip(N,("PI","EUH","CH","SOI"))]
C=Counter();dom=Counter();err=[];p=None
for i,(_,m,_) in enumerate(ed):
 j=(m.year,m.month); v=[a[j][i] for a in A]; u=M[j][i]
 err.append(abs(sum(v)-u))
 dom[N[max(range(len(v)),key=lambda k:abs(v[k]))]]+=1
 C["employment_opposite"]+=v[1]*u<0
 C["diffusion_opposite"]+=D[j][i]*u<0
 C["diffusion_neutral"]+=D[j][i]==0
 if p:
  p0,old,total=p
  vv=[a[p0][i] for a in A]; w0=M[p0][i]
  err.append(abs(sum(vv)-w0))
  dv=[a-b for a,b in zip(vv,old)]; du=w0-total
  C["component_opposing_revisions"]+=min(dv)<0<max(dv)
  C["cancellation_gt_half"]+=sum(map(abs,dv))>0 and abs(du)<.5*sum(map(abs,dv))
  C["employment_revision_opposite"]+=dv[1]*du<0
 p=(j,v,u)
print(json.dumps(dict(dominance=dom,counts=C,pairs=len(err),max_sum_error=max(err),sum_error_under_001=sum(x<=.01 for x in err))))
