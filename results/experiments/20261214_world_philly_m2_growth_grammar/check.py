import sys,hashlib,re,json
from pathlib import Path
from collections import Counter
import openpyxl
f=Path(sys.argv[1]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="925b1b3698a0954c6747281c1c078986e5be5530fa55c61bd36093927988639d"
w=openpyxl.load_workbook(f,read_only=True,data_only=True,keep_links=False)
s=w.active;h=next(s.values)
selected=[]
for i,x in enumerate(h):
 m=re.fullmatch(r'M2(1[7-9]|2[01])Q([1-4])',x or '')
 if m:selected.append((i,2000+int(m[1]),3*int(m[2])-1))
assert len(selected)==20
tab={i:{} for i,_,_ in selected}
for row in s.iter_rows(min_row=2,max_col=selected[-1][0]+1,values_only=True):
 y,m=map(int,row[0].split(':'))
 if y>=2022:break
 if y<2015:continue
 for i,_,_ in selected:
  v=row[i]
  if isinstance(v,(int,float)):
   assert v>0
   tab[i][12*y+m]=v

from math import log
from itertools import combinations
C=Counter();P=[];annual={};last=None
for i,y,m in selected:
 x=tab[i];k=max(x);l=lambda f,g: log(x[k-f]/x[k-g])
 assert all(k-d in x for d in (0,1,3,6,12))
 g=[12*l(0,1),4*l(0,3),l(0,12),4*(l(0,3)-l(3,6))]
 P.append(g)
 if last:
  lastk,lastv=last;C["revision_gt_0_1percent"]+=abs(x[lastk]/lastv-1)>.001
 last=k,x[k]
 for j,h in combinations(range(4),2):
  C[f'disagree_{j}_{h}']+=(g[j]>0)!=(g[h]>0)
 annual.setdefault(y,[]).append(g)
print(json.dumps(dict(comparisons=C,signs=[sum(row[k]>0 for row in P) for k in range(4)],
   largest_m1_m3_spread_pp=max(100*abs(row[0]-row[1]) for row in P),
   annual={y:[sum(row[k]>0 for row in vv) for k in range(4)] for y,vv in annual.items()})))
