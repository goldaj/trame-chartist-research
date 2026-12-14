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
 if y<2016:continue
 for i,_,_ in selected:
  v=row[i]
  if isinstance(v,(int,float)):
   assert v>0
   tab[i][12*y+m]=v
c=Counter();ages=Counter();p=None
for i,y,m in selected:
 k=max(tab[i]);age=(y*12+m)-k;ages[age]+=1
 assert age>0
 if p:
  j,l=p;assert l in tab[i] and l-1 in tab[j] and l-1 in tab[i]
  a,b=tab[j][l],tab[i][l];c['moves']+=1
  c['rev_gt_0_1percent']+=abs(b/a-1)>.001
  c['reversed_mom_sign']+=(a>tab[j][l-1])!=(b>tab[i][l-1])
  c['largest_abs_revision_pct']=max(c['largest_abs_revision_pct'],100*abs(b/a-1))
 p=(i,k)
print(json.dumps(dict(columns=len(selected),age_months=ages,stats=c)))
