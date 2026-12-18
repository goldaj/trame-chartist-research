from pathlib import Path
import hashlib, json, sys
import numpy as np
from scipy.special import logit
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.decomposition import PCA
file=Path(sys.argv[1])
with np.load(file) as data:
    h=hashlib.sha256()
    for k in data.files:
        h.update(k.encode())
        h.update(data[k].tobytes())
    assert h.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
    t,y,p,p0=[data[k] for k in ("t","y","additive","prior")]
    bank=np.column_stack([data[k] for k in ("daily","compass","price","volume","lean")])
at=lambda yr:int(np.datetime64(f"{yr}-01-01","s").astype(int))
assert t.min()>=at(2017) and t.max()<at(2022) and (np.diff(t)>0).all() and (t%86400==0).all()
slog=lambda p:logit(p.clip(1e-8,1-1e-8))
s=slog(p)-slog(p0)
train=t<at(2020)
test=~train
assert test.sum()==731 and np.array_equal(s>0,p>p0)
m=slog(bank)-slog(p0[:,None])
b=StandardScaler().fit(m[train]).transform(m)
pca=PCA(n_components=5,svd_solver="full").fit(b[train])
pc=pca.transform(b)
rp=b@np.linalg.qr(np.random.default_rng(6201).normal(size=(5,3)))[0]
def with_ctx(x):
    return np.column_stack((s,x))
def predict(x):
    fit=StandardScaler().fit(x[train])
    model=LogisticRegression(C=.1,max_iter=500,class_weight="balanced",random_state=6201)
    model.fit(fit.transform(x[train]),y[train])
    return model.predict(fit.transform(x[test])).astype(bool)
base=s[test]>0
Y=y[test].astype(bool)
tm=t[test]
_,ix=np.unique(tm//604800,return_inverse=True)
B=max(ix)+1
draw=np.random.default_rng(6201).integers(B,size=(1000,B))
den=np.array([np.bincount(ix,weights=Y==v,minlength=B) for v in (0,1)])
def ba(q,mask):
    return float((q[mask&Y].mean()+(~q[mask&~Y]).mean())/2)
def report(q):
    hit=q==Y; change=q!=base
    delta=hit.astype(int)-(base==Y)
    num=np.array([np.bincount(ix,weights=delta*(Y==v),minlength=B) for v in (0,1)])
    interval=np.quantile((num[:,draw].sum(-1)/den[:,draw].sum(-1)).mean(0),[.025,.975])
    return {"ba":ba(q,np.ones(len(Y),dtype=bool)),"year":{yr:ba(q,(tm>=at(yr))&(tm<at(yr+1))) for yr in (2020,2021)},
            "repairs":int((change&hit).sum()),"harms":int((change&~hit).sum()),"interval":interval.tolist()}
print(json.dumps({"first_pc_share":float(pca.explained_variance_ratio_[0]),"train":int(train.sum()),"monitor":int(test.sum()),
    "rows":{k:report(v) for k,v in {"twin":base,"margin_only":predict(s[:,None]),
    "lead_3":predict(with_ctx(pc[:,:3])),"without_first":predict(with_ctx(pc[:,1:4])),
    "random_3":predict(with_ctx(rp))}.items()}},indent=2))

