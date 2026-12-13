from pathlib import Path
from hashlib import sha256
import json
import numpy as np
P=Path('daily39/private_predictions.npz')
assert sha256(P.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(P) as z:t,y,p,q=[z[k] for k in ('t','y','prior','additive')]
assert len(t)==1826 and t.max()<1640995200 and np.all(np.diff(t)>0)
y=y.astype(bool);d=q>p;error=d!=y;D=86400
j2=np.searchsorted(t,t-2*D);j3=np.searchsorted(t,t-3*D)
keep=(t[j2]==t-2*D)&(t[j3]==t-3*D)
assert np.all(t[j2[keep]]<t[keep]-D) and np.all(t[j3[keep]]<t[j2[keep]])
bad2=error[j2]&error[j3];similar=(d[j2]==d)&(d[j3]==d)
ok2=~error[j2]&~error[j3]
th,yy,base=t[keep],y[keep],d[keep]
base_err=error[keep]
_,g=np.unique(th.astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)
rng=np.random.default_rng(20261213); idx=rng.integers(g.max()+1,size=(2000,g.max()+1))
den=np.array([np.bincount(g,weights=yy==i)[idx].sum(axis=1) for i in [0,1]])
assert (den>0).all()
def ba(a):return float((a[yy].mean()+(~a[~yy]).mean())/2)
def stat(f):
    pred=base^f
    gain=(pred==yy).astype(int)-(base==yy).astype(int)
    z=np.array([np.bincount(g,weights=gain*(yy==i))[idx].sum(axis=1) for i in [0,1]])
    return dict(n=int(f.sum()),ba=ba(pred),error_freq=float(base_err[f].mean()),repairs=[int((f&(yy==i)&base_err).sum()) for i in [0,1]],harms=[int((f&(yy==i)&~base_err).sum()) for i in [0,1]],oracle=ba(np.where(f&base_err,yy,base)),ci=np.quantile((z/den).mean(axis=0),[.025,.975]).tolist())
result={k:stat(v[keep]) for k,v in dict(two_wrong=bad2,two_wrong_same_sign=bad2&similar,two_right=ok2).items()}
print(json.dumps(dict(n=len(yy),base=ba(base),freq=float(base_err.mean()),result=result),sort_keys=True))
