import contextlib,hashlib,io,json,sys
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

f=Path(sys.argv.pop(1));pin="f9f340d732bf81391a97edc16fc785baefd6a6e9e46baeaa4d40edbaa210b61f"
assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
V={}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(f.read_text(),str(f),"exec"),V)
assert all(x["diversity_pair"]==[3,0] for x in V["out"].values())
t,y,p,q,P=[V[s] for s in ["t","y","p","q","P"]]
E=np.c_[V["F"]["cases"][0][4],P[:,2]]
dec=q>p;K=dec==y
opp=(E>p[:,None])!=dec[:,None];A=opp.any(1)
swap=np.divide((E*opp).sum(1),opp.sum(1),out=q.copy(),where=A)
assert np.all((swap[A]>p[A])==~dec[A])
X=np.c_[np.abs(q-p),np.abs(E-p[:,None]),opp,dec]
W=((E>p[:,None])==y[:,None]).astype(int)-K[:,None].astype(int)
def look(W):
    S=np.r_[np.zeros((1,2),int),np.cumsum(W,axis=0)]
    i=np.arange(len(W));j=np.maximum(i-30,0)
    return (S[i]-S[j])/np.maximum(i-j,1)[:,None]
L=look(W)
a=W.copy();a[50:]*=-11
np.testing.assert_equal(look(a)[:51],L[:51])
assert np.all(np.diff(t)>=86400)
year=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
M=t.astype("datetime64[s]").astype("datetime64[M]")
PRED={k:q.copy() for k in ["margins","with_recent"]}
train_n={}
for yr in (2019,2020,2021):
    m0=t<int(np.datetime64(str(yr),"s").astype(int))-20*86400
    tr=m0&A;ev=(year==yr)&A
    train_n[yr]=int(sum(tr))
    if sum(tr)<30 or len(np.unique(K[tr]))<2:continue
    for name,F in [("margins",X),("with_recent",np.c_[X,L])]:
        sc=StandardScaler().fit(F[tr])
        w=np.where(y[tr],.5/y[m0].mean(),.5/(~y[m0]).mean())
        D=LogisticRegression(C=.1,max_iter=500,tol=1e-10).fit(sc.transform(F[tr]),~K[tr],sample_weight=w)
        j=np.flatnonzero(ev);select=j[D.predict_proba(sc.transform(F[ev]))[:,1]>.5]
        PRED[name][select]=swap[select]
PRED["always_switch"]=swap
PRED["TWIN"]=q
out={}
def eval_one(m,placebo):
    Y=y[m];k=K[m];a=A[m];b=dec[m];month=M[m];prior=p[m]
    w=np.where(Y,.5/Y.sum(),.5/(~Y).sum())
    base=float(w@k); oracle=base+float(w@(~k&a))
    groups=[np.flatnonzero(month==mo) for mo in np.unique(month)]
    den=np.array([[sum((~Y)[j]),sum(Y[j])] for j in groups])
    draws=np.random.default_rng(20261215).integers(len(groups),size=(4096,len(groups)))
    out=dict(n=len(Y),available=int(sum(a)),base=base,oracle=oracle,metrics={})
    for name,pred in PRED.items():
        z=pred[m];S=(z>prior)!=b;assert np.all(~S|a)
        h=k^S;v=h.astype(int)-k.astype(int)
        num=np.array([[sum(v[j][~Y[j]]),sum(v[j][Y[j]])] for j in groups])
        d=num[draws].sum(1)/den[draws].sum(1)
        now=float(w@h); Q=dict(ba=now,brier=float(np.square(z-Y).mean()),switch=int(S.sum()),
              repairs=int(sum(S&~k)),harms=int(sum(S&k)),
              ci_pp=(100*np.quantile(d.mean(1),[.025,.975])).tolist())
        if placebo and name in ("margins","with_recent"):
            blocks=[np.flatnonzero((month==mo)&(b==side)&a) for mo in np.unique(month) for side in (False,True)]
            rst=np.repeat(base,256);rng=np.random.default_rng(20261215)
            for J in blocks:
                if not len(J):continue
                V=w[J]*(1-2*k[J].astype(int))
                possible=[V@np.roll(S[J],i) for i in range(len(J))]
                rst+=np.array(possible)[rng.integers(len(J),size=256)]
            Q["placebo_ge"]=int(sum(rst>=now-1e-14))
        out["metrics"][name]=Q
    return out
for yr in (2019,2020,2021):out[yr]=eval_one(year==yr,False)
out["pooled"]=eval_one(year>=2019,True)
assert abs(out["pooled"]["oracle"]-.6045539717593522)<1e-12
print(json.dumps(dict(replay_sha=pin,train_disagreements=train_n,results=out),indent=2))
