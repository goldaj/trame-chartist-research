from pathlib import Path
import csv,hashlib,sys,json
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize
B,C,A=map(Path,sys.argv[1:4])
pins=["2a1cd3bb7b3d82191b4a54a52354a9e8a53e8f3344adbcd03fd48532e0b9562b","78524a74e8a92c48a1512a563596fd4878dadbbc4ea36fb712d7cd3212ddfbcd","a89cd5a1ee110c826cee8986f4a4cefa675e95ccc51c14b00f04405b288e0afa"]
assert [hashlib.sha256(x.read_bytes()).hexdigest() for x in (B,C,A)]==pins
def day(x):return int(np.datetime64(x,"D").astype(int))
F={};S={}
s=B.read_text();i=s.index("SERIES_CODE,")
for r in csv.DictReader(s[i:].splitlines()):
    k=r["SERIES_CODE"];d=r["SURVEY_DATES"];v=r["VALUES"]
    assert d<"20220101" and len(d)==8
    if k!="FXERD04" or v=="null":continue
    stamp=day(d[:4]+"-"+d[4:6]+"-"+d[6:]);assert stamp not in F;F[stamp]=float(v)
for r in json.loads(C.read_bytes())["observations"]:
    d=day(r["d"]);v=float(r["FXUSDCAD"]["v"])/float(r["FXJPYCAD"]["v"])
    assert d<day("2022") and d not in S and v>0
    S[d]=v
G=np.array(sorted(F.keys()&S.keys()))
def token(o,F,S):
    j=np.searchsorted(G,o-2,side="right")-1
    if j<2:return None
    d=G[j];K=G[j-2:j+1]
    if o-d>7 or np.any(np.diff(K)>5):return None
    assert max(K)+2<=o
    a,b=[np.log([d[k] for k in K]) for d in (F,S)]
    return np.r_[o-d,d-G[j-1],a[-1]-a[-2],a[-1]-a[-3],b[-1]-b[-2],b[-1]-b[-3]]
d=np.array(sorted(F));r=np.diff(np.log([F[k] for k in d]))
i=np.arange(10,len(d)-1)
i=i[np.all(np.diff(d)[i[:,None]-np.arange(10,-1,-1)]<=5,axis=1)]
M0=[token(o,F,S) for o in d[i]]
i=i[np.array([x is not None for x in M0])];Z=np.stack([x for x in M0 if x is not None])
o=d[i];t=d[i+1];k=0
SS={d:(x if d+2<=o[k] else 7*x) for d,x in S.items()}
np.testing.assert_equal(token(o[k],F,SS),Z[k])
assert max(t)<day("2022")
R=r[i[:,None]-np.arange(10,0,-1)];Y=r[i]>0;tr=t<day("2020")
raw=A.read_text();a=raw.index("def process");b=raw.index("def score")
z=dict(np=np,minimize=minimize,expit=expit,y=Y)
exec(compile(raw[a:b],str(A),"exec"),z)
U=np.c_[R[:,-1],R[:,-3:].sum(1),R.sum(1),R.std(1)]
core=np.c_[U,Z[:,:2]]
P={k:z["fit"](f,tr) for k,f in dict(base=U,age=core,canada=np.c_[core,Z[:,4:]],tokyo_same_old_dates=np.c_[core,Z[:,2:4]],
  cross_diff=np.c_[core,Z[:,4:]-Z[:,2:4]]).items()}
result={}
for label,lo,hi in [("2020_21","2020","2022"),("2020","2020","2021"),("2021","2021","2022")]:
    m=(o>=day(lo))&(t<day(hi));y=Y[m];base=(P["age"][m]>.5)==y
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
print(json.dumps(dict(pins=pins,common_measurement_days=len(G),train=int(sum(tr)),results=result),indent=2))
