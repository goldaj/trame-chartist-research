import sys,json,re,math,hashlib
from pathlib import Path
from datetime import datetime
import numpy as np
from openpyxl import load_workbook
p=Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()=="803aaa140a4b4d15466508edb9363bcae1bf996b816a4d0aaf2d9437b85a1e0a"
w=load_workbook(p,read_only=True,data_only=True)
ed=[k for k in w.sheetnames if re.fullmatch(r"20[0-1][0-9]Q[1-4]|202[01]Q[1-4]",k)]
assert len(ed)==19 and (ed[0],ed[-1])==("2015Q4","2020Q2")
D={};errors=[];matched=0;bad={}
for k in ed:
    h=list(w[k].iter_rows(min_row=1,max_row=6,max_col=18,values_only=True))
    if not re.search(r"Final data point: "+k,h[2][0]):
        bad[k]=re.search(r"Final data point: (\d{4}Q[1-4])",h[2][0])[1]
        continue
    assert [h[4][j] for j in (2,7,12,17)]==['Output Gap','Trend Growth (g), Annualized','Other Determinants (z)','Natural Rate (r*)']
    assert all(h[5][j]=='US' for j in (2,7,12,17))
    d={}
    for row in w[k].iter_rows(min_row=7,max_col=18,values_only=True):
        t=row[0]
        if not isinstance(t,datetime):continue
        assert t.year<2022
        q=f"{t.year}Q{(t.month-1)//3+1}"
        assert q<=k and q not in d
        if q<"2015Q3":continue
        g,z,r=(float(row[j]) for j in (7,12,17));assert all(math.isfinite(z0) for z0 in (g,z,r))
        d[q]=r
        errors.append(abs(g+z-r));matched+=1
    assert max(d)==k
    D[k]=d
def previous(k):
    y=int(k[:4]);q=int(k[-1])
    return f'{y}Q{q-1}' if q>1 else f'{y-1}Q4'
pairs=[(a,b) for a,b in zip(ed,ed[1:]) if a in D and b in D]
assert bad=={'2019Q2':'2019Q1'}
out={}
for name in ('next','terminal'):
    L=[];R=[];dr=[]
    for a,b in pairs:
        if name=='terminal':b=ed[-1]
        q=previous(a);x,y=D[a][a],D[b][a]
        L.append((x,y));R.append((x-D[a][q],y-D[b][q]));dr.append(abs(x-y)*100)
    out[name]=dict(level_sign_changes=sum(np.sign(a)!=np.sign(b) for a,b in L),change_sign_changes=sum(np.sign(a)!=np.sign(b) for a,b in R),median_abs_level_revision_bp=float(np.median(dr)),max_abs_level_revision_bp=max(dr))
assert max(errors)<1e-8
print(json.dumps(dict(editions=len(ed),compared=len(pairs),quarantined=bad,identity_cells=matched,max_identity_error=max(errors),results=out),indent=2,default=int))
