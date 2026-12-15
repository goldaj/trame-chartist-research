from pathlib import Path
import contextlib,hashlib,io,json,sys
from collections import Counter
import numpy as np
parent=Path(sys.argv[1]);gld=sys.argv[4]
pin="91d3819e2722d941b93de75fc258d91713695533b67f7ce628c07c9892b02e20"
raw=parent.read_bytes();assert hashlib.sha256(raw).hexdigest()==pin
src=raw.decode();src=src[:src.index('P={k:fit')]
def read(s,name):
    z={};prev=sys.argv[:]
    try:
        sys.argv=[str(parent),name,gld]
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(s,str(parent),"exec"),z)
    finally:sys.argv=prev
    return z
B=read(src,sys.argv[2])
F=read(src.replace("0a899de2c2adeae414f9420c41ef1e62fbab74f0ff1e516586db4623b2fd451f",
                   "0e7bfcc0e5213fb4573f317eeebbfccbc969efe15140c971551b54a4d64cd6db").replace("DCOILBRENTEU","DEXUSEU"),sys.argv[3])
def byweek(a):
    w=(a+3)//7;c=Counter(w);return {k:i for i,k in enumerate(w) if c[k]==1}
a=byweek(B["o"]);b=byweek(F["o"]);weeks=sorted(a.keys()&b.keys())
I=np.array([a[w] for w in weeks]);J=np.array([b[w] for w in weeks])
def d(s):return np.datetime64(s,"D").astype(int)
train=(B["t"][I]<d("2020"))&(F["t"][J]<d("2020"))
assert train.sum()>60
result={}
for key,W,K in [("brent",B,I),("fx",F,J)]:
    A=W["A"];C=W["C"];L=W["L"];V=W["V"]
    tr=np.isin(np.arange(len(A)),K[train])
    words=np.sign(V).astype(int)*(1+(np.abs(V)>np.median(np.abs(V[tr]))))
    Z=np.array([W["process"](s)[0][0] for s in words.tolist()])
    pred={k:W["fit"](f,tr)[K] for k,f in dict(simple=A,strict=np.c_[A,Z],clock=np.c_[A,C],batch_path=np.c_[A,C,L]).items()}
    pred["constant"]=np.full(len(K),.5)
    result[key]={}
    for year in (2020,2021):
        m=(B["o"][I]>=d(str(year)))&(F["o"][J]>=d(str(year)))&(B["t"][I]<d(str(year+1)))&(F["t"][J]<d(str(year+1)))
        assert not np.any(m&train)
        group=np.asarray(weeks)[m]*7-3
        _,g=np.unique(group.astype("datetime64[D]").astype("datetime64[M]"),return_inverse=True)
        yy=W["Y"][K][m];N=np.c_[np.bincount(g,weights=yy),np.bincount(g,weights=~yy)]
        rg=np.random.default_rng(20261215);Q=rg.integers(len(N),size=(1200,len(N)))
        X=N[Q].sum(1);good=np.all(X>0,axis=1);base=(pred["simple"][m]>.5)==yy
        res={}
        for k,r in pred.items():
            w=r[m];h=(w>.5)==yy;v=h.astype(int)-base.astype(int)
            U=np.c_[np.bincount(g,weights=v*yy),np.bincount(g,weights=v*~yy)]
            change=100*(U[Q[good]].sum(1)/X[good]).mean(1)
            res[k]=dict(ba=float((h[yy].mean()+h[~yy].mean())/2),brier=float(np.square(w-yy).mean()),
                        repairs=int(sum(h&~base)),harms=int(sum(~h&base)),ci_pp=np.quantile(change,[.025,.975]).tolist())
        result[key][year]=dict(n=int(sum(m)),scores=res)
print(json.dumps(dict(common_weeks=len(weeks),same_origin_day=int(sum(B["o"][I]==F["o"][J])),train=int(sum(train)),results=result),indent=2))
