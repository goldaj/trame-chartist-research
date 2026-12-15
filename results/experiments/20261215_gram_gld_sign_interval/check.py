from datetime import datetime,date
from decimal import Decimal as D, ROUND_HALF_UP
from collections import Counter
import hashlib,json,re,sys
from pathlib import Path
from openpyxl import load_workbook
p=Path(sys.argv[1]);pin="5d465c2c13ca78a6e90651e5a8d4e5dd55ab34079616ac72b6d0fab359e566a1"
assert hashlib.sha256(p.read_bytes()).hexdigest()==pin
def sign(x):return int(x>0)-int(x<0)
def cert(a,b):
    if any(v is None for v in (a,b)):return None
    diff=a[0]-b[0];rad=(a[1]+b[1])/2
    return sign(diff) if abs(diff)>rad else 0
assert cert((D(5),D('.01')),(D(5),D('.001')))==0
assert cert((D('5.01'),D('.01')),(D(5),D('.01')))==0
assert cert((D('5.02'),D('.01')),(D(5),D('.01')))==1
def item(cell):
    v=cell.value
    if not isinstance(v,(float,int)) or v<=0:return None
    match=re.fullmatch(r'\$?0(?:\.(0+))?',cell.number_format)
    if not match:return None
    unit=D(10)**(-len(match.group(1) or ""))
    return D(str(v)).quantize(unit,rounding=ROUND_HALF_UP),unit
def raw(a,b):
    if not all(isinstance(v,(float,int)) and v>0 for v in (a,b)):return 0
    z=a/b-1
    return sign(z) if abs(z)>.00005 else 0
m={}
with p.open("rb") as f:
    s=load_workbook(f,read_only=True,data_only=True)["US GLD Historical Archive"]
    R=s.iter_rows();h=[k.value for k in next(R)]
    assert h[0]=="Date" and h[1]=="Closing Price" and "NAV/Share" in h[3] and "Indicative" in h[4] and "Mid point" in h[5]
    for row in R:
        a=row[0].value
        if isinstance(a,str):
            try:a=datetime.strptime(a,"%d-%b-%Y")
            except ValueError:continue
        if not isinstance(a,date) or a.year>=2022:continue
        yr=a.year;g="2004_07" if yr<2008 else "2008_14" if yr<2015 else "2015_18" if yr<2019 else "2019_21"
        x=cert(item(row[5]),item(row[4]));y=cert(item(row[1]),item(row[3]));
        w=row[6].value;w=sign(w) if isinstance(w,(float,int)) else 0
        u,v=(raw(row[i].value,row[j].value) for i,j in ((5,4),(1,3)))
        m.setdefault(g,Counter()).update(rows=1,pair_supported=int(x is not None),pair_cert=int(bool(x)),
          nav_cert=int(bool(y)),pair_vs_nav_opposite=int((x or 0)*(y or 0)<0),
          pair_vs_print_opposite=int((x or 0)*w<0),
          fixed_pair_cert=int(bool(u)),fixed_pair_vs_nav_opposite=int(u*v<0),fixed_pair_vs_print_opposite=int(u*w<0),
          raw_numeric_pair=sum(isinstance(row[k].value,(float,int)) and row[k].value>0 for k in (4,5))==2)
print(json.dumps(dict(pin=pin,windows=m),indent=2))
