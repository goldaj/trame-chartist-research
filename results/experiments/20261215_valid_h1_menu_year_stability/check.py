from pathlib import Path
from hashlib import sha256
import sys,json,itertools
import numpy as np
def read(p,pin):
    p=Path(p); assert sha256(p.read_bytes()).hexdigest()==pin
    with np.load(p) as x:return dict(x)
a=read(sys.argv[1],"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
b=read(sys.argv[2],"a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01")
for k in ('t','y','prior','cut'):np.testing.assert_equal(a[k],b[k])
t=a['t'];origin=t-3600
assert len(t)==43800 and (t%3600==0).all() and (np.diff(t)>0).all() and t.max()<1640995200
ys=origin.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
names=sorted(['min1','min5','min15','only_shape','only_h1'])
P=np.stack([b[k]>a['prior'] for k in names])
base=a['cut']>a['prior']
Y=a['y']
def fit(y,k):
    idx=list(itertools.combinations(range(len(names)),k))
    scores=[]
    for yr in (2017,2018,2019):
        m=(ys==yr)&(t<1577836800)
        z=y[m]
        w=np.where(z,.5/sum(z),.5/sum(~z))
        g=(P[:,m]==z)&(base[m]!=z)
        cap=w@g.any(0)
        scores.append([float(w@g[list(I)].any(0)/cap) for I in idx])
    s=np.array(scores)
    res={'worst':int(np.argmax(s.min(0))),'mean':int(np.argmax(s.mean(0)))}
    for k,j in enumerate((2017,2018,2019)):
        res['without_'+str(j)]=int(np.argmax(s[np.arange(3)!=k].mean(0)))
    return {nm:(idx[i],s[:,i].tolist()) for nm,i in res.items()}
def evalmenu(i,yr):
    m=ys==yr;z=Y[m];u=base[m];P0=P[:,m]
    w=np.where(z,.5/sum(z),.5/sum(~z))
    g=(P0==z)&(u!=z)
    hit=u==z
    avail=float(w@g.any(0))
    sub=float(w@g[list(i)].any(0))
    votes=P0[list(i)].sum(0)
    forecast=np.where(votes*2==len(i),u,votes*2>len(i))
    return dict(n=len(z),cut=float(w@hit),fraction=sub/avail,oracle=float(w@hit)+sub,
                vote=float(w@(forecast==z)),missed_repairs=int(sum(g.any(0)&~g[list(i)].any(0))))
out={}
for k in (2,3):
    R=fit(Y,k)
    assert R==fit(np.where(ys>=2020,~Y,Y),k)
    out[k]={nm:dict(menu=[names[q] for q in I],train_fractions=J,monitor={j:evalmenu(I,j) for j in (2020,2021)})
            for nm,(I,J) in R.items()}
print(json.dumps(out,indent=2))
