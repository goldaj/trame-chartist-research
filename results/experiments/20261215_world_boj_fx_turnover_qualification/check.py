from pathlib import Path
import hashlib,json,sys,csv
from collections import Counter
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize
B,C,A=map(Path,sys.argv[1:4])
pins=["2a1cd3bb7b3d82191b4a54a52354a9e8a53e8f3344adbcd03fd48532e0b9562b","493a45eee6e9c98acb49cc72af5bbde638dc22c3c5bb73ca0ba0d6c42c018196","a89cd5a1ee110c826cee8986f4a4cefa675e95ccc51c14b00f04405b288e0afa"]
assert [hashlib.sha256(x.read_bytes()).hexdigest() for x in (B,C,A)]==pins
def day(x):return int(np.datetime64(x,"D").astype(int))
def stamp(d):return day(d[:4]+"-"+d[4:6]+"-"+d[6:])
def read(file):
    s=file.read_text();i=s.index("SERIES_CODE,")
    for r in csv.DictReader(s[i:].splitlines()):
        d=r["SURVEY_DATES"];assert len(d)==8 and d<"20220101"
        yield r["SERIES_CODE"],stamp(d),r["VALUES"],r["UNIT"]
D={}
for k,d,v,unit in read(B):
    if k!="FXERD04" or v=="null":continue
    assert unit=="Yen per U.S. Dollar";D[d]=float(v)
key=["FXERD06","FXERD07","FXERD35","FXERD36"];E={k:{} for k in key};C0={k:Counter() for k in key}
for k,d,v,unit in read(C):
    assert unit=="Million U.S. Dollars"
    if v=="null":C0[k]["missing"]+=1;continue
    x=float(v);assert x>=0
    E[k][d]=x;C0[k]["observed"]+=1;C0[k]["zero"]+=x==0
T=np.array(sorted(set.intersection(*(set(E[k]) for k in key))))
D0=np.array([[E[k][j] for k in key] for j in T])
dt=np.array(sorted(D))
def token(o,V):
    j=np.searchsorted(T,o-2,side="right")-1
    k=np.searchsorted(dt,o)
    if k<2:return None
    d=dt[k-2];j=min(j,np.searchsorted(T,d,side="right")-1)
    if j<21 or o-T[j]>7 or np.any(np.diff(T[j-21:j+1])>5) or not np.all(V[j-21:j+1]>0):return None
    assert T[j]<=d and T[j]+2<=o
    def at(j):
        a,b,c,d=np.log(V[j-20:j+1]).T
        x=np.c_[a,c,b-a,d-c];return x[-1]-np.median(x[:-1],axis=0)
    return np.r_[o-T[j],at(j),at(j-1)]
rr=np.diff(np.log([D[j] for j in dt]));ii=np.arange(10,len(dt)-1)
ii=ii[np.all(np.diff(dt)[ii[:,None]-np.arange(10,-1,-1)]<=5,axis=1)]
M0=[token(o,D0) for o in dt[ii]]
ii=ii[np.array([x is not None for x in M0])];Z=np.stack([x for x in M0 if x is not None])
o=dt[ii];t=dt[ii+1];i0=len(o)//2;M=D0.copy();M[T>o[i0]-2]*=7
np.testing.assert_equal(token(o[i0],M),Z[i0])
R=rr[ii[:,None]-np.arange(10,0,-1)];Y=rr[ii]>0;tr=t<day("2019")
raw=A.read_text();a=raw.index("def process");b=raw.index("def score")
z=dict(np=np,minimize=minimize,expit=expit,y=Y)
exec(compile(raw[a:b],str(A),"exec"),z)
U=np.c_[R[:,-1],R[:,-3:].sum(1),R.sum(1),R.std(1)];age=np.c_[U,Z[:,0]]
P={k:z["fit"](f,tr) for k,f in dict(base=U,age=age,spot=np.c_[age,Z[:,1:3]],full=np.c_[age,Z[:,1:5]],
   delayed=np.c_[age,Z[:,5:9]]).items()}
result={}
for label,lo,hi in [("2019_21","2019","2022"),("2019","2019","2020"),("2020","2020","2021"),("2021","2021","2022")]:
    m=(o>=day(lo))&(o<day(hi));y=Y[m];base=(P["age"][m]>.5)==y
    _,gg=np.unique(o[m].astype("datetime64[D]").astype("datetime64[M]"),return_inverse=True)
    M=np.c_[np.bincount(gg,weights=y),np.bincount(gg,weights=~y)]
    rg=np.random.default_rng(20261215);J=rg.integers(len(M),size=(1200,len(M)));Q=M[J].sum(1)
    res={}
    for name,p in P.items():
        w=p[m];c=(w>.5)==y;v=c.astype(int)-base.astype(int)
        U0=np.c_[np.bincount(gg,weights=v*y),np.bincount(gg,weights=v*~y)]
        delta=100*(U0[J].sum(1)/Q).mean(1)
        res[name]=dict(ba=float((c[y].mean()+c[~y].mean())/2),brier=float(np.square(w-y).mean()),repair=int(sum(c&~base)),harm=int(sum(~c&base)),
           ci_pp=np.quantile(delta,[.025,.975]).tolist())
    result[label]=dict(n=int(sum(m)),scores=res)
print(json.dumps(dict(pins=pins,volume_days=len(T),coverage=C0,train=int(sum(tr)),results=result),indent=2))
