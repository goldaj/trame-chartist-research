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
        vals=[q.findtext("{"+NS+"}"+prefix+f"_{m}YEAR") for m in (5,10,30)]
        if any(not x for x in vals):continue
        z=[100*Decimal(x) for x in vals];assert all(x==int(x) for x in z)
        assert day not in grid
        grid[day]=np.array(z,dtype=int)
    return grid
def forward(z):return 2*z[1]-z[0]
assert forward([-1,1,0])==3 and forward([1,-1,0])==-3
from itertools import product
from collections import Counter
import json

def s(x):return int(x>0)-int(x<0)
def direct(x,y):
    return {(s(a),s(b),s(b-a)) for a,b in product(x,y)}
def exact(a,b,c,d):
    knots=sorted({a,b,c,d,0}); pts={3*x for x in knots}
    pts|={x*2+y for x,y in zip(knots,knots[1:])}
    pts|={x+y*2 for x,y in zip(knots,knots[1:])}
    return direct([x for x in pts if a*3<=x<=b*3],[x for x in pts if c*3<=x<=d*3])

def main(real,nom):
    sha(real,"ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004")
    sha(nom,"879fb2f5bb2f0cee08971ba17fd2e98f304342c64622ce2ecad267a40ad430ef")
    R,N=data(real,"TC"),data(nom,"BC");days=sorted(R.keys()&N.keys())
    out=Counter();hist=Counter()
    for a,b in zip(days,days[1:]):
        if b-a>4*D:continue
        r,n=int(forward(R[b]-R[a])),int(forward(N[b]-N[a]))
        x,y,z,w=r-3,r+3,n-3,n+3
        Q=exact(x,y,z,w)
        assert Q==direct(range(x*3,y*3+1),range(z*3,w*3+1))
        M=set(product(*map(set,zip(*Q))))
        hist[len(Q)]+=1
        out["dates"]+=1;out["dates_pruned"]+=M!=Q
        out["triples_pruned"]+=len(M-Q);out["full_certificates"]+=len(Q)==1
        for i,k in ((1,"nominal"),(2,"residual")):
            j=all(t[0]*t[i]==-1 for t in Q)
            m=all(t[0]*t[i]==-1 for t in M)
            assert j==m
            out[k+"_certified"]+=j
    print(json.dumps(dict(metrics=out,hist=hist),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
