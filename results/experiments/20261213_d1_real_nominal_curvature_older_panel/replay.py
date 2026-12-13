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
        vals=[q.findtext("{"+NS+"}"+prefix+f"_{m}YEAR") for m in (5,10,30)]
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
def main(rootR,rootN,ref):
    sha(ref,"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383")
    out={}
    for year,(hr,hn) in PINS.items():
        real=Path(rootR)/f"{year}.xml";nom=Path(rootN)/f"yield-{year}.xml";sha(real,hr);sha(nom,hn)
        R,N=data(real,"TC",year),data(nom,"BC",year);ds=sorted(R.keys()&N.keys());ev={}
        for a,b in zip(ds,ds[1:]):
            if b-a>4*D:continue
            r,n=R[b]-R[a],N[b]-N[a];C,V=curve(r),curve(n);at=b+2*D
            assert at not in ev and at>=b+D+6*3600
            naive=bool(C*V<0)
            ev[at]=(bool(r[1]*n[1]<0),naive,bool(naive and min(abs(C),abs(V))>10))
        events=[sum(x[k] for x in ev.values()) for k in range(3)]
        h=dict(source=[len(R),len(N)],common=len(ds),changes=len(ev),events=events,common_robust_ten=sum(x[0] and x[2] for x in ev.values()))
        if year!=2016:
            with np.load(ref,allow_pickle=False) as g:
                use=(g["t"]>=B(year))&(g["t"]<B(year+1));t,y,p,q=(g[k][use] for k in ("t","y","prior","additive"))
            assert len(t)==365
            y=y.astype(bool);pred=q>p;err=y!=pred;base=float((pred[y].mean()+(~pred[~y]).mean())/2);den=[int(sum(y==c)) for c in (0,1)]
            mat=np.array([ev.get(int(o),(False,False,False)) for o in t-D])
            h["base"]=base;h["arms"]=[]
            for j in range(3):
                m=mat[:,j];bad=[int(sum((y==c)&m&err)) for c in (0,1)]
                h["arms"].append(dict(n=int(m.sum()),errors=bad,ceiling=base+sum(bad[c]/(2*den[c]) for c in (0,1))))
        if year==2021:assert events==[31,54,2] and round(h["arms"][2]["ceiling"]*100,3)==55.698
        out[year]=h
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
