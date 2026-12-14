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
def main(real,nom,ref):
    sha(real,"ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004")
    sha(nom,"879fb2f5bb2f0cee08971ba17fd2e98f304342c64622ce2ecad267a40ad430ef")
    sha(ref,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
    R,N=data(real,"TC"),data(nom,"BC");dates=sorted(R.keys()&N.keys())
    ev={}
    for a,b in zip(dates,dates[1:]):
        if b-a>4*D:continue
        r,n=R[b]-R[a],N[b]-N[a]
        C,V=forward(r),forward(n);at=b+D+6*3600
        assert at%3600==0 and at>b and at not in ev
        vals=[int(r[1]),int(V),int(V-C)]
        guards=[1,3,6]
        naive=[C*z<0 for z in vals]
        robust=[q and abs(C)>3 and abs(z)>g for q,z,g in zip(naive,vals,guards)]
        ev[at]=tuple(naive+robust)
    with np.load(ref,allow_pickle=False) as g:
        use=(g["t"]>=B(2021))&(g["t"]<B(2022));t,y,p,q=(g[k][use] for k in ("t","y","prior","cut"))
    assert len(t)==8760

    y=y.astype(bool);pred=q>p;err=y!=pred;orig=t-3600
    base=float((pred[y].mean()+(~pred[~y]).mean())/2);den=[int(sum(y==c)) for c in (0,1)]
    times=np.array(sorted(ev))
    last=np.searchsorted(times,orig,side="right")-1
    change=np.array([ev[x] for x in times],bool)
    assert len(ev)>200 and np.all(change[:,3:]<=change[:,:3])
    ages=orig-times[np.maximum(last,0)]
    assert np.min(ages[last>=0])>=0
    out=dict(n=len(y),source_days=[len(R),len(N)],common_days=len(dates),events=len(ev),baseline=base,arms={})
    for i,k in enumerate(("ten_naive","nominal_naive","residual_naive","ten_robust","nominal_robust","residual_robust")):
        out["arms"][k]={}
        for h in (1,24):
            m=(last>=0)&(ages<h*3600)&change[np.maximum(last,0),i]
            bad=[int(sum((y==c)&m&err)) for c in (0,1)]
            out["arms"][k][h]=dict(n=int(m.sum()),dates=int(len(set(last[m]))),errors=bad,ceiling=base+sum(bad[c]/(2*den[c]) for c in (0,1)))
    out['releases']=change.sum(axis=0).tolist()
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])

