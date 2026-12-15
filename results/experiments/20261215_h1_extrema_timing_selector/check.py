import contextlib,hashlib,io,json,sys
from pathlib import Path
import numpy as np
argv=sys.argv[:]
def replay(path,args):
    b=Path(path).read_bytes()
    sys.argv=[argv[0],*args]; z={}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(b.decode(),path,'exec'),z)
    return z,hashlib.sha256(b).hexdigest()
L,h=replay(argv[1],argv[3:]);F,k=replay(argv[2],[argv[1],*argv[3:]])
for a in ('o','t','y','p','years'):
    np.testing.assert_array_equal(L[a],F[a])
np.testing.assert_array_equal(L['arms']['CUT'],F['arms']['CUT'])
from scipy.special import logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
Y=L["y"];p=L["p"];year=L["years"]
cut=L["arms"]["CUT"]>p
s,t=[logit(Z["arms"]["dates"])-logit(p) for Z in (L,F)]
c=logit(L["arms"]["CUT"])-logit(p)
a=s>0;b=t>0;d=a!=b
X=np.column_stack([np.abs(s),np.abs(t),np.abs(c),np.sign(s),np.sign(t),np.sign(c),F["X"][:,:9]-L["X"][:,:9]])
m=(year==2020)&d;q=year==2021
assert np.max(L["t"][m])<=min(L["o"][q])
sc=StandardScaler().fit(X[m]);clf=LogisticRegression(C=.1,max_iter=500).fit(sc.transform(X[m]),(b==Y)[m])
prob=np.zeros(len(Y));prob[q]=clf.predict_proba(sc.transform(X[q]))[:,1]
preds={"CUT":cut,"lag":a,"fresh":b,"margin":np.where(np.abs(t)>np.abs(s),b,a),"select":np.where(prob>.5,b,a)}
y=Y[q]; w=np.where(y,.5/sum(y),.5/sum(~y))
H={k:v[q]==y for k,v in preds.items()}; _,g=np.unique(L["o"][q].astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)
weights=np.stack([np.bincount(g,weights=~y),np.bincount(g,weights=y)],axis=1)
sel=np.random.default_rng(20261215).integers(len(weights),size=(2000,len(weights)))
den=weights[sel].sum(1)
def bs(h):
    x=np.stack([np.bincount(g,weights=h&~y),np.bincount(g,weights=h&y)],axis=1)
    return 100*(x[sel].sum(1)/den).mean(1)
out={}
for k,h in H.items():
    out[k]=dict(ba=float(w@h),switched=int(sum(h!=H["lag"])),refs={j:dict(fixes=int(sum(h&~H[j])),harms=int(sum(~h&H[j])),ci_pp=np.quantile(bs(h)-bs(H[j]),[.025,.975]).tolist()) for j in ("lag","CUT")})
print(json.dumps(dict(trained=int(m.sum()),n=int(q.sum()),disagreement=int(sum(d&q)),arms=out),indent=2))
