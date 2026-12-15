from pathlib import Path
import hashlib,json,sys,csv
from collections import Counter
import numpy as np
from research.token_grammar.triscope import fit
B,C=map(Path,sys.argv[1:3])
pins=["2a1cd3bb7b3d82191b4a54a52354a9e8a53e8f3344adbcd03fd48532e0b9562b","493a45eee6e9c98acb49cc72af5bbde638dc22c3c5bb73ca0ba0d6c42c018196","ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"]
assert [hashlib.sha256(x.read_bytes()).hexdigest() for x in (B,C,Path("exotic54/private_predictions.npz"))]==pins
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
with np.load('exotic54/private_predictions.npz') as ref:t,y,p,q=[ref[k] for k in ('t','y','prior','cut')]
assert len(t)==43800 and t.max()<1640995200 and np.all(t%3600==0)
o=(t-3600)//86400
u,inverse=np.unique(o,return_inverse=True)
raw=[token(a,D0) for a in u]
valid=np.array([a is not None for a in raw]); V=np.array([a if a is not None else np.zeros(9) for a in raw]); admitted=set()
ok=valid[inverse];X=V[inverse]
for a in u[valid]:
    cap=min(dt[np.searchsorted(dt,a)-2],a-2);admitted.add(int(T[np.searchsorted(T,cap,side="right")-1]))
for i in np.flatnonzero(valid)[::5]:
    stamp=min(dt[np.searchsorted(dt,u[i])-2],u[i]-2)
    future=D0.copy();future[T>stamp]=0
    np.testing.assert_equal(token(u[i],future),V[i])
features={'age':X[:,:1],'spot':X[:,:3],'full':X[:,:5],'delay':np.c_[X[:,0],X[:,5:]]}
P={'CUT':q.copy(),**{k:q.copy() for k in features}}
Y=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
for yr in range(2017,2022):
    tr=ok&(t<int(np.datetime64(str(yr),'s').astype(int))-20*86400)
    ev=ok&(Y==yr)
    if sum(tr)>=2160 and np.any(ev):
        for k,f in features.items():P[k][ev]=fit(f,q,y,tr,ev)
def ba(c,z):return float((c[z].mean()+c[~z].mean())/2)
hit={k:(v>p)==y for k,v in P.items()}
mo=t.astype('datetime64[s]').astype('datetime64[M]')
groups=[np.flatnonzero(mo==j) for j in np.unique(mo)]
rng=np.random.default_rng(20261215)
draws=[np.concatenate([groups[x] for x in rng.integers(len(groups),size=len(groups))]) for _ in range(1200)]
scores={}
for k,h in hit.items():
    c=hit['CUT'];age=hit['age']
    scores[k]=dict(ba=ba(h,y),brier=float(np.square(P[k]-y).mean()),repair=int(sum(h&~c)),harm=int(sum(~h&c)),
       ci_vs_age=np.quantile([100*(ba(h[x],y[x])-ba(age[x],y[x])) for x in draws],[.025,.975]).tolist(),
       by_year={str(j):ba(h[Y==j],y[Y==j]) for j in range(2017,2022)})
print(json.dumps(dict(pins=pins,n=len(t),active=int(sum(ok)),future_checks=len(np.flatnonzero(valid)[::5]),active_days=int(sum(valid)),distinct_prints=len(admitted),scores=scores),indent=2))
