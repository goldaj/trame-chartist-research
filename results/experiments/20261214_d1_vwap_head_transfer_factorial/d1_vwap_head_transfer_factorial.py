from d1_lagged_vwap_occupation import load, SHAS
from pathlib import Path
from hashlib import sha256
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.utils.class_weight import compute_sample_weight
import json,numpy as np,sys
EXTRA=['432471ba212041fedae0edeceffc18b71eb3cdfd60b2a75a59dd92a2de2e3b60','73050e76f337b5dcb6f9580cc02be81847198a2e34a22e94128cbe42ffcbf6e0','e5b3cc33ea278777052e7ca405eb7d937571df40dd48fe9fd2ae46e69699b8c3']
def table(p,year):
    t,F,y=load(p,year)
    B=F[1];X=np.c_[B,F[2][:,-1],F[3][:,-1]]
    assert np.isfinite(X).all()
    return t,X,y
def run(files):
    assert [sha256(p.read_bytes()).hexdigest() for p in files]==EXTRA+list(SHAS)
    data=[table(p,i) for p,i in zip(files,[2013,2014,2015,2016,2021])]
    t,V,yy=data[-1]
    with np.load(files[-1],allow_pickle=False) as g:
        i,j=np.nonzero(g['t'][:,None]==t[None,:]);y=g['y'][i].astype(bool)
        q0=g['additive'][i]>g['prior'][i];p0=g['additive'][i]
        assert np.array_equal(y,yy[j])
    _,b=np.unique((t[j]+3*86400)//604800,return_inverse=True)
    K=b.max()+1;i=np.random.default_rng(20261214).integers(K,size=(2048,K));w=lambda v:np.bincount(b,weights=v,minlength=K)[i].sum(axis=1)
    def score(p,q,r):
        delta=(q==y).astype(int)-(r==y).astype(int)
        return dict(ba=float((q[y].mean()+(~q[~y]).mean())/2),brier=float(np.mean((p-y)**2)),
                    repairs=int((delta==1).sum()),harms=int((delta==-1).sum()),ci95=np.quantile(.5*(w(delta*y)/w(y)+w(delta*~y)/w(~y)),[.025,.975]).tolist())
    out=dict(monitor=len(y),TWIN=score(p0,q0,q0),arms={})
    for start in (0,3):
        X=np.concatenate([v[1] for v in data[start:4]])
        Y=np.concatenate([v[2] for v in data[start:4]])
        assert all(data[k][0][-1]<data[k+1][0][0] for k in range(start,3))
        for kind in ('logit','boost'):
            pp=[]
            for d in (3,5):
                if kind=='logit': f=LogisticRegression(C=1.,class_weight='balanced',solver='lbfgs').fit(X[:,:d],Y)
                else:f=GradientBoostingClassifier(n_estimators=60,max_depth=2,min_samples_leaf=20,learning_rate=.05,random_state=20261214).fit(X[:,:d],Y,sample_weight=compute_sample_weight('balanced',Y))
                pp.append(f.predict_proba(V[j,:d])[:,1])
            a,c=pp
            out['arms'][f'{2013+start}:{kind}']=dict(train=len(Y),terminal=score(a,a>.5,q0),joint=score(c,c>.5,q0),joint_vs_terminal=score(c,c>.5,a>.5),brier_delta=float(np.mean((c-y)**2-(a-y)**2)))
    return out
if __name__=='__main__':print(json.dumps(run(list(map(Path,sys.argv[1:]))),indent=2))
