from d1_flat_trade_state_transfer import year,SH
from pathlib import Path
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
import hashlib,json
def run():
    T={yr:year(yr) for yr in SH}
    X,Y=[np.concatenate([T[yr][i] for yr in (2013,2014,2015,2016)]) for i in (2,1)]
    Z,Y1,K=[np.concatenate([T[yr][i] for yr in (2020,2021)]) for i in (0,1,2)]
    p=Path('daily39/private_predictions.npz')
    assert hashlib.sha256(p.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    with np.load(p) as D:
        t=D['t'].astype('int64')-86400;b=D['additive']>D['prior'];y=D['y'].astype(bool)
    Z,i,j=np.intersect1d(Z,t,return_indices=True)
    label=Y1[i];assert np.array_equal(label,y[j]) and Z.max()+86400<1640995200
    K=K[i]
    bins=[.02,.10,.25,.50,.75]
    f=np.digitize(X[:,4],bins)
    a=np.bincount(f,minlength=6);b2016=np.bincount(np.digitize(T[2016][2][:,4],bins),minlength=6)
    r=np.divide(b2016,a,where=a>0,out=np.zeros(6,dtype=float))
    V=r[f]
    _,g=np.unique(Z.astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    den=np.stack([np.bincount(g,weights=(label==s)) for s in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    def ba(hit):return float(np.mean([hit[label==s].mean() for s in (False,True)]))
    def delta(hit,other):
        d=hit.astype(int)-other.astype(int)
        sums=np.stack([np.bincount(g,weights=d*(label==s)) for s in (False,True)])
        return np.quantile(.5*(sums[:,boot].sum(axis=-1)/den[:,boot].sum(axis=-1)).sum(axis=0),[.025,.975]).tolist()
    out=dict(n=len(i),train=len(Y),counts_full=a.tolist(),counts_2016=b2016.tolist(),twin=ba(b[j]==label))
    for k,W in [('uniform',np.ones(len(Y))),('match2016',V)]:
        W=W/(2*np.bincount(Y.astype(int),weights=W)[Y.astype(int)])*len(Y)
        assert np.allclose(np.bincount(Y.astype(int),weights=W),len(Y)/2)
        out[k]=dict(effective_n=float(W.sum()**2/np.sum(W**2)))
        for tag,c in [('price',[0,1,2]),('split',[0,1,2,4,5])]:
            S=StandardScaler().fit(X[:,c],sample_weight=W)
            model=LogisticRegression(C=1.,max_iter=1000).fit(S.transform(X[:,c]),Y,sample_weight=W)
            P=model.predict_proba(S.transform(K[:,c]))[:,1];hit=(P>.5)==label
            out[k][tag]=dict(ba=ba(hit),brier=float(np.mean((P-label)**2)))
            if k=='uniform':out['ref_'+tag]=hit
            else:
                ref=out.pop('ref_'+tag)
                out[k][tag].update(ci_vs_uniform=delta(hit,ref),changed=int((hit!=ref).sum()))
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
