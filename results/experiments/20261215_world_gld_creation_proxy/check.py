import hashlib,sys,json
from pathlib import Path
from datetime import datetime,date
import numpy as np
from openpyxl import load_workbook
p=Path(sys.argv[1]);pin="5d465c2c13ca78a6e90651e5a8d4e5dd55ab34079616ac72b6d0fab359e566a1"
assert hashlib.sha256(p.read_bytes()).hexdigest()==pin
def num(x):return float(x) if isinstance(x,(int,float)) and x>0 else np.nan
V={}
with p.open("rb") as f:
 s=load_workbook(f,read_only=True,data_only=True)["US GLD Historical Archive"];R=s.values;h=next(R)
 assert h[2]=='Ounces of Gold per Share' and h[3]=='NAV/Share at 10:30am NYT' and h[8]=='Total Ounces of Gold in the Trust' and h[10]=='Total Net Asset Value in the Trust'
 for r in R:
    a=r[0]
    if isinstance(a,str):
        try:a=datetime.strptime(a,"%d-%b-%Y")
        except ValueError:continue
    if not isinstance(a,date) or a.year>=2022:continue
    d=a.date().isoformat() if isinstance(a,datetime) else a.isoformat()
    x,y,z,w=map(num,(r[8],r[2],r[10],r[3]))
    assert d not in V
    V[d]=(x/y,z/w)
K=100000
def approx(A):return K*np.rint(A/K)
dates=np.array(sorted(V),dtype='datetime64[D]');A=np.array([V[str(d)] for d in dates]);B=approx(A);E=np.abs(A-B);C=E<=5000
scores={}
for lo,hi in [('2004','2008'),('2008','2015'),('2015','2019'),('2019','2022')]:
 m=(dates>=np.datetime64(lo))&(dates<np.datetime64(hi))
 days=np.all(np.isfinite(A),axis=1)
 ix=np.flatnonzero(m&days)
 j=ix[1:];k=ix[:-1]
 t=(np.diff(dates[ix]).astype(int)<=5)&C[j].all(1)&C[k].all(1)
 d=np.sign(B[j]-B[k]);a,b=d[t].T
 scores[lo]=dict(rows=int(sum(m)),valid=np.isfinite(A[m]).sum(0).tolist(),at_most_5000=C[m].sum(0).tolist(),
     errors=np.nanquantile(E[m],[.5,.9,.99],axis=0).tolist(),
     paired=int(sum(t)),same=int(sum(a==b)),opposite=int(sum(a*b<0)),nonzero_and_zero=int(sum((a==0)^(b==0))),
     unchanged_agreement=int(sum((a==0)&(b==0))))
check={}
for d,s in [('2020-09-30',434400000),('2021-09-30',340300000)]:
 v=np.array(V[d]);check[d]=dict(approx_matches=(approx(v)==s).tolist(),absolute_error_shares=np.abs(v-s).tolist())
print(json.dumps(dict(pin=pin,audited=check,windows=scores),indent=2))
