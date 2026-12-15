from datetime import datetime,date
from pathlib import Path
import sys,hashlib,json,numbers
from openpyxl import load_workbook
import numpy as np
x,j=map(Path,sys.argv[1:3])
pins=["5d465c2c13ca78a6e90651e5a8d4e5dd55ab34079616ac72b6d0fab359e566a1","54664782832f03ee3e2160f43a8b715742c8da73a7caed407bd4b9c714461d32"]
assert [hashlib.sha256(k.read_bytes()).hexdigest() for k in (x,j)]==pins
old={d:float(v) for d,v in json.loads(j.read_text())}
def num(v):
    if isinstance(v,numbers.Real) and np.isfinite(v):return float(v)
    return float('nan')
V={}
with x.open("rb") as f:
    s=load_workbook(f,read_only=True,data_only=True)["US GLD Historical Archive"]
    R=s.iter_rows(); h=[k.value for k in next(R)]
    assert h[:7]==["Date","Closing Price","Ounces of Gold per Share","NAV/Share at 10:30am NYT","Indicative Price per Share at 4:15pm NYT","Mid point of bid/ask spread at 4:15pm NYT","Premium/Discount of GLD Mid Point vs Indicative Value of GLD at 4:15pm NYT"]
    for row in R:
        a=row[0].value
        if isinstance(a,str):
            try:a=datetime.strptime(a,"%d-%b-%Y")
            except ValueError:continue
        if not isinstance(a,date) or a.year>=2022:continue
        d=a.date().isoformat() if isinstance(a,datetime) else a.isoformat()
        assert d not in V
        q=[num(row[k].value) for k in (1,3,4,5,6)]
        if np.isfinite(q[-1]):
            fmt=row[6].number_format
            if '%' not in fmt:
                q[-1]/=100
        V[d]=q
assert len(old)==4309
matched=set(V)&set(old)
diff=[abs(V[d][0]-old[d]) for d in matched if V[d][0]>0]
def sg(x):
    return np.where(abs(x)<=.00005,0,np.sign(x))
result={}
for l,a,b in [('2004_07',2004,2008),('2008_14',2008,2015),('2015_18',2015,2019),('2019_21',2019,2022)]:
    A=np.array([v for d,v in V.items() if a<=int(d[:4])<b])
    cl,nav,val,mid,printed=A.T
    valid=(mid>0)&(val>0); joint=valid&(cl>0)&(nav>0); p=valid&np.isfinite(printed)
    x=mid[valid]/val[valid]-1
    k=mid[p]/val[p]-1
    v=cl[joint]/nav[joint]-1
    result[l]=dict(rows=len(A),close=int(sum(cl>0)),nav=int(sum(nav>0)),indicative=int(sum(val>0)),midpoint=int(sum(mid>0)),
        paired=int(sum(valid)),joint_nav_close=int(sum(joint)),imprinted=int(sum(p)),
        printed_zero=int(sum(printed[p]==0)),sign_disagreement_printed=int(sum(sg(k)!=np.sign(printed[p]))),
        sign_wrong_nonzero=int(sum((sg(k)*np.sign(printed[p]))<0)),
        alternative_decimal_unit_abs_error_bp_median=float(np.median(abs(k-printed[p]*100))*1e4) if p.any() else None,
        print_abs_error_bp_median=float(np.median(abs(k-printed[p]))*1e4) if p.any() else None,
        pair_near_zero=int(sum(sg(x)==0)),opp_nav=int(sum((sg(mid[joint]/val[joint]-1)*sg(v))<0)))
print(json.dumps(dict(pins=pins,sessions=len(V),matched=len(matched),compared_close=len(diff),close_mismatch_cents=int(sum(v>.005 for v in diff)),
               results=result),indent=2))
