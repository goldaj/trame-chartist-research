from pathlib import Path
import xml.etree.ElementTree as ET
from datetime import datetime,timezone
from decimal import Decimal
import sys,hashlib,json
import numpy as np
B=lambda y,m=1:int(datetime(y,m,1,tzinfo=timezone.utc).timestamp())
D=86400
NS='http://schemas.microsoft.com/ado/2007/08/dataservices'
def sha(p,x):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==x
def data(path,prefix):
    grid={}
    for q in ET.parse(path).getroot().iter():
        if not q.tag.endswith("}properties"):continue
        txt=q.findtext("{"+NS+"}NEW_DATE");assert txt
        day=int(datetime.fromisoformat(txt[:10]+'T00:00:00+00:00').timestamp())
        assert B(2021)<=day<B(2022)
        if day>=B(2021,12):continue
        vals=[q.findtext("{"+NS+"}"+prefix+f"_{m}YEAR") for m in (5,7,10,20,30)]
        if any(not x for x in vals):continue
        z=[100*Decimal(x) for x in vals];assert all(x==int(x) for x in z)
        assert day not in grid
        grid[day]=np.array(z,dtype=int)
    return grid
def forward(z):return 2*z[1]-z[0]
assert forward([-1,1,0])==3 and forward([1,-1,0])==-3
from fractions import Fraction
from collections import Counter
T=(5,7,10,20,30)
def e(x):return [25*x[i]-(30-T[i])*x[0]-(T[i]-5)*x[4] for i in (1,2,3)]
def recover(x):
    y=[Fraction(0),Fraction(0)];s=Fraction(0)
    for i in range(1,4):
        a,b=T[i]-T[i-1],T[i+1]-T[i]
        n=b*(x[i]-x[i-1])-a*(x[i+1]-x[i])
        s-=Fraction(n,a*b);y.append(y[-1]+s*b)
    return e(y)
def main(real):
    sha(real,"ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004")
    q=data(real,"TC");k=sorted(q);assert k
    c=Counter();signs=Counter()
    for a,b in zip(k,k[1:]):
        if b-a>4*D:continue
        x=(q[b]-q[a]).tolist();f=e(x)
        assert f==recover(x)
        assert f[1]==5*(5*x[2]-4*x[0]-x[4])
        z=[(int(v>50)-int(v< -50)) for v in f]
        c["events"]+=1
        for i,y in enumerate((7,10,20)):c[f"cert_{y}"]+=bool(z[i])
        c["outer_strict_ten_not"]+=bool((z[0] or z[2]) and not z[1])
        c["outer_ten_strict_opposition"]+=bool(z[1] and (-z[1] in (z[0],z[2])))
        c["outer_pair_strict_opposition"]+=z[0]*z[2]<0
        signs[",".join(map(str,z))]+=1
    print(json.dumps(dict(metrics=c,source_days=len(k),sign_codes=signs),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
