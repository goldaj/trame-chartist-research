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
def data(path,prefix,year):
    grid={}
    for q in ET.parse(path).getroot().iter():
        if not q.tag.endswith("}properties"):continue
        txt=q.findtext("{"+NS+"}NEW_DATE");assert txt
        day=int(datetime.fromisoformat(txt[:10]+'T00:00:00+00:00').timestamp())
        assert B(year)<=day<B(year+1)
        if day>=B(year,12):continue
        vals=[q.findtext("{"+NS+"}"+prefix+f"_{m}YEAR") for m in (5,7,10,20,30)]
        if any(not x for x in vals):continue
        z=[100*Decimal(x) for x in vals];assert all(x==int(x) for x in z)
        assert day not in grid
        grid[day]=np.array(z,dtype=int)
    return grid
def curve(z):return 5*z[1]-4*z[0]-z[2]
assert curve([2+3*x for x in (5,10,30)])==0
assert curve([1,0,1])==-5
assert curve([-1,1,-1])==10
assert not abs(curve([-1,1,-1]))>10

PINS={
2016:("88dc26cb5fe76e60ff2c53ab2b0f06621e5c0f079f1e4b3bbe8f205c7ba56a29","a642d27190edc3300d129e7d438f89aaadb8e710b2f19f5a67d4f41be7af81f1"),
2017:("a4379b97527ec15e8ca7fb62c8939b066ab7956cd9afa07a6458a2fa9c433e2d","ab84933e840ff4772b1e34a8998f60dc69533533bc16cba4df3e3dbd6de1fbec"),
2021:("ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004","879fb2f5bb2f0cee08971ba17fd2e98f304342c64622ce2ecad267a40ad430ef")
}

def K(z):
    a,b,c,d,e=map(int,z)
    q=13*(5*c-4*a-e)-5*(13*c-10*b-3*d)
    assert q==50*b+15*d-52*a-13*e
    return q
assert K([-3,-2,-3,3,-3])==140
def main(rootR,rootN):
    out={}
    for year,(hr,hn) in PINS.items():
        real=Path(rootR)/f"{year}.xml";nom=Path(rootN)/f"yield-{year}.xml";sha(real,hr);sha(nom,hn)
        R,N=data(real,"TC",year),data(nom,"BC",year);ds=sorted(R.keys()&N.keys());vals=[];used=set()
        for a,b in zip(ds,ds[1:]):
            if b-a>4*D:continue
            u=b+2*D;assert u>=b+D+6*3600 and u not in used
            used.add(u);vals.append([K(R[b]-R[a]),K(N[b]-N[a])])
        v=np.array(vals,dtype=int);r,n=v.T
        arms={}
        for limit in (0,130,260):
            A=np.abs(r)>limit;B=np.abs(n)>limit
            arms[str(limit)]={"real":int(A.sum()),"nominal":int(B.sum()),"both":int((A&B).sum()),"opposite":int((A&B&(r*n<0)).sum())}
        out[year]=dict(common=len(ds),changes=len(v),certificates=arms)
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
