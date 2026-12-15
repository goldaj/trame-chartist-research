from pathlib import Path
import csv,hashlib,json,sys
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize

pins=["54664782832f03ee3e2160f43a8b715742c8da73a7caed407bd4b9c714461d32","6bd237336890067e23a4b81fb0b690a6b955477b74f0e71488859452ac27f450","c06b238128a10fa8c994584116e7db9530061dbf2252764871f96cba351a13de"]
p=list(map(Path,sys.argv[1:4]))
assert [hashlib.sha256(f.read_bytes()).hexdigest() for f in p]==pins
def load_csv(f,k):
    def val(x):
        try:return float(x)
        except ValueError:return np.nan
    return {r["observation_date"]:val(r[k]) for r in csv.DictReader(f.open()) if "2017"<=r["observation_date"]<"2022"}
a={d:v for d,v in json.loads(p[0].read_text()) if "2017"<=d<"2022"}
C={"GLD":a,"SP500":load_csv(p[1],"SP500"),"BRENT":load_csv(p[2],"DCOILBRENTEU")}
S=[{d for d,v in s.items() if np.isfinite(v) and v>0} for s in C.values()]
cal=sorted(set.intersection(*S))
T=np.array(cal,dtype="datetime64[D]");gap=np.diff(T).astype(int);assert np.all(gap>0)
i=np.arange(10,len(T)-1);i=i[np.all(gap[i[:,None]-np.arange(10,-1,-1)]<=5,axis=1)]
o=T[i];t=T[i+1];M=o.astype("datetime64[M]")
tr=t<np.datetime64("2019")
def feat(r):
    h=0; last={0:0}; H=[0]; found=[None,None]
    for j,k in enumerate(r,1):
        h+=k;H.append(h)
        if h in last:
            mid=H[last[h]+1:j]
            if mid:
                d=sum(v-h for v in mid);area=(d>0)-(d<0)
                if found[1] is None:found[1]=area
                if found[0] is None and min(mid)<h<max(mid):found[0]=area
        last[h]=j
    return [int(value or 0) for value in found]
assert feat([-1,2,1,-2])[0]==1
assert feat([-1,1,1,-1])[0]==0
def fit(X,Y):
    mu=X[tr].mean(0);sd=X[tr].std(0);sd[sd==0]=1
    A=np.c_[np.ones(len(X)),(X-mu)/sd];Z=A[tr];Y=Y[tr]
    w=np.where(Y,.5/Y.mean(),.5/(1-Y.mean()))
    def calc(c):
        l=Z@c;C=c.copy();C[0]=0
        return float(np.mean(w*(np.logaddexp(0,l)-Y*l))+.03*(C@C)),Z.T@(w*(expit(l)-Y))/len(Y)+.06*C
    p=minimize(calc,np.zeros(A.shape[1]),method="BFGS",jac=True,tol=1e-8)
    assert p.success or np.linalg.norm(p.jac)<1e-6
    return expit(A@p.x)
B={}
for k,s in C.items():
    r=np.diff(np.log([s[d] for d in cal]))
    R=r[i[:,None]-np.arange(10,0,-1)];Y=r[i]>0;V=R[:,-8:]
    X=np.c_[R[:,-1],R[:,-3:].sum(1),R.sum(1),R.std(1)]
    e=np.sign(V).astype(int)*(1+(np.abs(V)>np.median(np.abs(V[tr]))))
    N=np.array([feat(v) for v in e.tolist()])
    B[k]=(Y,[fit(v,Y) for v in [X,np.c_[X,N[:,0]],np.c_[X,N[:,1]]]])
out={}
for lbl,lo,hi in [("2019-20","2019","2021"),("2021","2021","2022")]:
    mask=(o>=np.datetime64(lo))&(t<np.datetime64(hi))
    G=[np.flatnonzero(mask&(M==j)) for j in np.unique(M[mask])]
    draws=np.random.default_rng(42).integers(len(G),size=(4096,len(G)))
    carry={};out[lbl]=dict(n=int(mask.sum()),assets={})
    for k,(Y,P) in B.items():
        den=np.stack([np.bincount(Y[g].astype(int),minlength=2) for g in G])
        d=den[draws].sum(1);H=[(q>.5)==Y for q in P]
        s={}
        for tag,h,q in zip(["returns","strict","free"],H,P):
            v=h.astype(int)-H[0].astype(int)
            n=np.stack([np.bincount(Y[g].astype(int),weights=v[g],minlength=2) for g in G])
            D=50*(n[draws].sum(1)/d).sum(1)
            if tag=="strict":carry[k]=D
            s[tag]=dict(ba=float((h[mask&Y].mean()+h[mask&~Y].mean())/2),
                        brier=float(np.square(q[mask]-Y[mask]).mean()),repairs=int(sum(mask&(v==1))),
                        harms=int(sum(mask&(v==-1))),ci_pp=np.quantile(D,[.025,.975]).tolist())
        out[lbl]["assets"][k]=s
    out[lbl]["between_strict_gains_ci_pp"]={k:np.quantile(carry["BRENT"]-carry[k],[.025,.975]).tolist() for k in ["GLD","SP500"]}
print(json.dumps(dict(n_common=len(T),n_train=int(tr.sum()),pins=pins,results=out),indent=2))
