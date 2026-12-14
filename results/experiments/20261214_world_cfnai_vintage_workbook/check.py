import hashlib,sys,json
from collections import Counter
from pathlib import Path
from datetime import datetime
import openpyxl
f=Path(sys.argv[1])
assert hashlib.sha256(f.read_bytes()).hexdigest()=="6fcfff4b93ccf9699f0ce5180cf584e870d92596e764e60420a53aa007957afd"
w=openpyxl.load_workbook(f,read_only=True,data_only=True)
ed=list(w["release_dates"].iter_rows(min_row=18,max_row=53,max_col=4,values_only=True))
assert len(ed)==36 and {r[0].year for r in ed}=={2019,2020,2021}
S=w["cfnai_realtime"]; rr=S.iter_rows(max_col=71,values_only=True)
H=next(rr)
assert list(H[1::2])==[f'CF{m.month}{m.year}' for _,m,_,_ in ed[1:]]
assert list(H[2::2])==[f'CF3{m.month}{m.year}' for _,m,_,_ in ed[1:]]
rows={};rowsdate={}
for r in rr:
 try:t=datetime.strptime(r[0],"%d-%b-%Y")
 except (ValueError,TypeError):
  if isinstance(r[0],datetime): t=r[0]
  else:raise
 if t.year>=2022:break
 rows[(t.year,t.month)]=r;rowsdate[(t.year,t.month)]=t
rev=[];levels=[];diff=[];p=None
for i,(d,m,a,_) in enumerate(ed[1:]):
 j=1+2*i
 t=rows[(m.year,m.month)];v=t[j]; assert v is not None
 if p:
  p_m,p_v=p
  vp=rows[p_m][j]; assert vp is not None
  rev.append(vp-p_v)
  levels.append((vp>0)!=(p_v>0))
  diff.append((v>vp)!=(v>p_v))
 p=((m.year,m.month),v)
# Contemporary printed May/June 2020 reports, rounded to the source precision.
def num(obs,i):return round(rows[obs][1+2*i],2)
assert (num((2020,4),15),num((2020,3),15),num((2020,3),14))==(-16.74,-4.97,-4.19)
assert (num((2020,5),16),num((2020,4),16),num((2020,4),15))==(2.61,-17.89,-16.74)
print(json.dumps(dict(matched_editions=len(ed)-1,lags=dict(Counter((d-a).days for d,_,a,_ in ed[1:])),
 release_minus_month_end=dict(Counter((d-rowsdate[(m.year,m.month)]).days for d,m,_,_ in ed[1:])),reviews=len(rev),
 rev_abs_gt_010=sum(abs(x)>.1 for x in rev),reverse_sign=sum(levels),diff_sign=sum(diff),
 worst_abs=max(abs(x) for x in rev),edition_label_diff=sum((d.year,d.month)!=(m.year,m.month) for d,m,_,_ in ed[1:]))))
