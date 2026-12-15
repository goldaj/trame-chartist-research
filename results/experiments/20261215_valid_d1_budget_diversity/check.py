import builtins,contextlib,hashlib,io,json,sys
from itertools import combinations
from pathlib import Path
import numpy as np
fam=Path(sys.argv.pop(1)).resolve()
f=Path(sys.argv.pop(1))
p1="ca022db24b638f0296f13beb5985759aa57676a680f258820cab4a0a9b915bf7"
p2="6a38a79d93efa623c8a1d29b893138505cfc2442a2ca74280612965418e1e144"
assert hashlib.sha256(fam.read_bytes()).hexdigest()==p1 and hashlib.sha256(f.read_bytes()).hexdigest()==p2
sys.path.insert(0,str(fam.parent))
F={"__name__":"__main__"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(builtins.compile(fam.read_text(),str(fam),"exec"),F)
def capture(s,f,m):
    mark='    hits=(pred>p[:,None])==y[:,None];'
    if isinstance(s,str) and mark in s and s.startswith("from pathlib import Path\nfrom hashlib import sha256"):
        s=s.replace(mark,"    globals()['bundle']=(t,y,p,q,pred)\n"+mark)
    return builtins.compile(s,f,m)
z={"__name__":"__main__","compile":capture}
with contextlib.redirect_stdout(io.StringIO()):
    exec(builtins.compile(f.read_text(),str(f),"exec"),z)
t,y,p,q,P=z["bundle"]
for a,b in zip([t,y,p,q],F["cases"][0][:4]):np.testing.assert_equal(a,b)
E=np.c_[[a[4] for a in F["cases"]]].T
assert E.shape==(len(y),3)
E=np.c_[E,P[:,2:]]>p[:,None];B=q>p;K=B==y
assert E.shape==(1826,6) and np.unique(E,axis=1).shape[1]==6
G=E==y[:,None];R=G&~K[:,None]
pairs=list(combinations(range(6),2))
def ba(a,y):
    return float((a[y].mean()+a[~y].mean())/2)
def greedy(tr):
    yy=y[tr];w=np.where(yy,.5/yy.sum(),.5/(~yy).sum());r=R[tr];chosen=[];u=np.zeros(len(yy),bool)
    for _ in range(2):
        j=max((k for k in range(6) if k not in chosen),key=lambda j:(float(w@(r[:,j]&~u)),-j))
        chosen.append(j);u|=r[:,j]
    return chosen
Y=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
group=t.astype("datetime64[s]").astype("datetime64[M]")
A=np.zeros(len(Y),bool);C=A.copy()
out={}
for yr in (2019,2020,2021):
    m=Y==yr;tr=t<int(np.datetime64(str(yr),"s").astype(int))-20*86400
    pool=sorted(range(6),key=lambda j:(-ba(G[tr,j],y[tr]),j))[:2]
    greedy2=greedy(tr)
    b=K[m];ym=y[m]
    score=lambda v:ba(b|R[m][:,v].any(1),ym)
    A[m]=b|R[m][:,pool].any(1);C[m]=b|R[m][:,greedy2].any(1)
    u=R[m][:,pool].any(1);v=R[m][:,greedy2].any(1)
    out[yr]=dict(n=int(m.sum()),train=int(tr.sum()),base=ba(b,ym),accuracy_pair=pool,diversity_pair=greedy2,
        accuracy_oracle=score(pool),diversity_oracle=score(greedy2),six=score(list(range(6))),
        uniform_mean=float(np.mean([score(k) for k in pairs])),
        uniform_ge_diverse=int(sum(score(k)>=score(greedy2)-1e-12 for k in pairs)),
        extra_repairs=int(sum(v&~u)),lost_repairs=int(sum(u&~v)))
mask=Y>=2019;M=[np.flatnonzero(mask&(group==j)) for j in np.unique(group[mask])]
rng=np.random.default_rng(20261215);d=[]
for _ in range(2000):
    x=np.concatenate([M[i] for i in rng.integers(len(M),size=len(M))]);d.append(ba(C[x],y[x])-ba(A[x],y[x]))
print(json.dumps(dict(pins=[p1,p2],ids=["amplitude","era","lane","binary","events","occupancy"],
    by=out,pooled=dict(n=int(mask.sum()),accuracy=ba(A[mask],y[mask]),diversity=ba(C[mask],y[mask]),
                        ci=np.quantile(d,[.025,.975]).tolist())),indent=2))
