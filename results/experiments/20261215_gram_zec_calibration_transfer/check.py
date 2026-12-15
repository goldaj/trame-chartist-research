from pathlib import Path
import contextlib,hashlib,io,json,sys
import numpy as np
f=Path(sys.argv.pop(1));pin="bd167f3e20d90152fa711956f2999de1a26e5a5026d981968959cbe64145bee9"
assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
D={}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(f.read_text(),str(f),"exec"),D)
A,R,T,Y,time,word,fit=[D[k] for k in ("A","R","T","Y","time","word","fit")]
V=R[:,-8:];test=T>=time("2021");assert sum(test)==365
trains={"short":T<time("2020"),"long":T<time("2021")}
thresholds={k:float(np.median(np.abs(V[v]))) for k,v in trains.items()}
Toks={}
for k,theta in thresholds.items():
    W=np.sign(V).astype(int)*(1+(np.abs(V)>theta))
    F=np.array([word(v) for v in W.tolist()])
    Toks[k]=(W,F[:,0])
a,b=Toks.values()
lhs,rhs=a[1][test],b[1][test]
def ba(h,y):return float((h[y].mean()+h[~y].mean())/2)
o=D["o"][test];Y0=Y[test];mo=o//(7*86400);G=[np.flatnonzero(mo==j) for j in np.unique(mo)]
rng=np.random.default_rng(20261215);boot=[np.concatenate([G[j] for j in rng.integers(len(G),size=len(G))]) for _ in range(2000)]
out={}
for lbl,train in trains.items():
    q=fit(A,train)[test];B=(q>.5)==Y0;E={};W={}
    for c,(_,v) in Toks.items():
        p=fit(np.c_[A,v],train)[test];h=(p>.5)==Y0;W[c]=h
        E[c]=dict(ba=ba(h,Y0),brier=float(np.square(p-Y0).mean()),repair=int(sum(h&~B)),harm=int(sum(~h&B)),on_token_change=int(sum((h!=B)&(lhs!=rhs))))
    out[lbl]=dict(base=ba(B,Y0),cells=E,
        ci_long_minus_short_token_pp=(100*np.quantile([ba(W["long"][i],Y0[i])-ba(W["short"][i],Y0[i]) for i in boot],[.025,.975])).tolist())
assert abs(out["short"]["cells"]["short"]["ba"]-D["O"]["fit_2019"][2021]["scores"]["strict"]["ba"])<1e-12
assert abs(out["long"]["cells"]["long"]["ba"]-D["O"]["fit_2019_20"][2021]["scores"]["strict"]["ba"])<1e-12
print(json.dumps(dict(pin=pin,test=int(sum(test)),threshold=thresholds,
    letter_change=int(np.any(a[0][test]!=b[0][test],axis=1).sum()),token_change=int(sum(lhs!=rhs)),
    short_nonzero=int(sum(lhs!=0)),long_nonzero=int(sum(rhs!=0)),
    flip_sign=int(sum(lhs*rhs<0)),cells=out),indent=2))
