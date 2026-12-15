from pathlib import Path
import hashlib,json,argparse
a=argparse.ArgumentParser();a.add_argument("--independent-support",action="store_true");opt=a.parse_args()
import numpy as np
from research.token_grammar.wickchoir import read,bars
H=86400
f=Path("daily39/private_predictions.npz")
ref="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
assert hashlib.sha256(f.read_bytes()).hexdigest()==ref
t,y,p,q=[np.load(f)[k] for k in ("t","y","prior","additive")]
end=1640995200;assert len(t)==1826 and t.max()<end
s,X=read("H1",Path("input"),3600);k=s<end;s,X=s[k],X[k];pin="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
assert hashlib.sha256(s.astype("<i8").tobytes()+X.astype("<f8").tobytes()).hexdigest()==pin
ht,hx=bars(s,X,H,3600);D=dict(zip(ht,hx[:,3]));o=t-H
np.testing.assert_equal(np.array([D[b]>D[a] for a,b in zip(o,t)]),y)
def word(r):
    n=np.abs(r).sum()
    c=np.cumsum(r)
    return np.r_[r.reshape(3,4).sum(1)/n if n else np.zeros(3), np.mean(np.sign(c[-1]-c[:-1]))]
R=np.cumsum(np.arange(12.))
np.testing.assert_allclose(word(R*9),word(R),atol=1e-14)
np.testing.assert_allclose(word(-R),-word(R),atol=1e-14)
def get(o,D):
    k=o-H*np.arange(12,-1,-1)
    if not all(j in D for j in k):return None
    r=np.diff(np.log([D[j] for j in k]))
    return np.r_[word(r),np.sign(r[-2:])]
F=[get(j,D) for j in o];valid=np.array([v is not None for v in F])
i=np.flatnonzero(valid)[0];D1={k:v if k<=o[i] else 7*v for k,v in D.items()};np.testing.assert_equal(F[i],get(o[i],D1))
A=np.array([v if v is not None else np.zeros(6) for v in F])
P={k:q.copy() for k in ["TWIN","direct","terminal","penultimate"]};frac={}
year=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
err=y.astype(float)-q
def neighbors(distance,dates):
    J=np.argsort(distance,kind="stable");S=[]
    for j in J:
        if all(abs(dates[j]-dates[k])>=12*H for k in S):S.append(j)
        if len(S)==24:return np.array(S,int)
    return None
for yr in (2018,2019,2020,2021):
    boundary=int(np.datetime64(str(yr),"s").astype(int));tr=np.flatnonzero(valid&(t<boundary-20*H))
    ev=np.flatnonzero(valid&(year==yr));z=0;n=0;ed=t[tr]
    for j in ev:
        plus=np.square(A[tr,:4]-A[j,:4]).sum(1)
        if not opt.independent_support:
            minus=np.square(A[tr,:4]+A[j,:4]).sum(1)
            if neighbors(plus,ed) is None or neighbors(np.minimum(plus,minus),ed) is None:continue
        for key,d in [("direct",plus),("terminal",plus+(A[tr,5]!=A[j,5])),
                      ("penultimate",plus+(A[tr,4]!=A[j,4]))]:
            ix=neighbors(d,ed)
            if ix is not None:P[key][j]=np.clip(q[j]+.25*err[tr[ix]].mean(),0,1)
base=(q>p)==y;mo=t.astype("datetime64[s]").astype("datetime64[M]")
groups=[np.flatnonzero(mo==j) for j in np.unique(mo)]
rg=np.random.default_rng(20261215)
boot=[np.concatenate([groups[i] for i in rg.integers(len(groups),size=len(groups))]) for _ in range(1000)]
def ba(h,z):return float((h[z].mean()+h[~z].mean())/2)
W={}
direct_correct=(P["direct"]>p)==y
for k,w in P.items():
    h=(w>p)==y
    W[k]=dict(ba=ba(h,y),brier=float(np.square(w-y).mean()),repair=int(sum(h&~base)),harm=int(sum(~h&base)),
              ci_pp=(100*np.quantile([ba(h[x],y[x])-ba(base[x],y[x]) for x in boot],[.025,.975])).tolist(),
              vs_direct_ci_pp=(100*np.quantile([ba(h[x],y[x])-ba(direct_correct[x],y[x]) for x in boot],[.025,.975])).tolist(),
              annual={str(j):ba(h[year==j],y[year==j]) for j in range(2017,2022)})
print(json.dumps(dict(n=len(y),eligible=int(sum(valid)),ref=ref,source=pin,scores=W),indent=2))
