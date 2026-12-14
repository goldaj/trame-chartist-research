from h1_typed_neutral_common_and_native import typed_features,SH
from d1_flat_trade_state_transfer import SH as full_SH
from pathlib import Path
import numpy as np,hashlib,json

def run():
    SH.update({2020:full_SH[2020]})
    seq={}
    for year in (2020,2021):
        times,X=typed_features(year)
        seq.update({int(t//3600)-1:x for t,x in zip(times,X)})
    f=Path('daily39/private_predictions.npz')
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    with np.load(f) as D:
        t=D['t'].astype('int64')-86400;p=D['additive']>D['prior'];y=D['y'].astype(bool)
    assert len(t)==1826 and (t%86400==0).all() and t.max()+86400<1640995200
    i=[];v=[]
    for j,k in enumerate(t//3600):
        mat=[seq.get(int(s)) for s in range(k-23,k)]
        if any(x is None for x in mat):continue
        i.append(j);v.append(np.sign(np.sum(mat,axis=0)))
    Y=y[i];Q=p[i];ok=Q==Y;a,b=np.array(v).T
    w=.5/np.bincount(Y.astype(int))[Y.astype(int)];wg=.5/np.bincount(y.astype(int))[y.astype(int)]
    base=float(w[ok].sum());gl=float(wg[p==y].sum());both=(a!=0)&(b!=0);union=(a!=0)|(b!=0)
    _,g=np.unique(t[i].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    den=np.stack([np.bincount(g,weights=(Y==s)) for s in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    def compare(x,y0):
        d=x.astype(int)-y0.astype(int)
        sums=np.stack([np.bincount(g,weights=d*(Y==s)) for s in (False,True)])
        return np.quantile(.5*(sums[:,boot].sum(axis=-1)/den[:,boot].sum(axis=-1)).sum(axis=0),[.025,.975]).tolist()
    out=dict(n=len(i),local_twin=base,twin=gl,typed=int((a!=0).sum()),naive=int((b!=0).sum()),
            common=int(both.sum()),opposed=int((a*b<0).sum()),union_repairs=int((union&~ok).sum()),
            union_global_oracle=gl+float(wg[i][union&~ok].sum()))
    preds={}
    for tag,v,mask in [('typed',a,a!=0),('naive',b,b!=0),('typed_common',a,both),('naive_common',b,both)]:
        hit=np.where(mask,v>0,Q)==Y;preds[tag]=hit
        d=hit.astype(int)-ok.astype(int)
        out[tag+'_scores']=dict(local=base+float(w@d),gl=gl+float(wg[i]@d),repair=int((d>0).sum()),harm=int((d<0).sum()),
                                ci_vs_twin=compare(hit,ok))
    supported=(preds['typed']|preds['naive'])&~ok
    out.update(offered_repairs=int(supported.sum()),offered_global_oracle=gl+float(wg[i][supported].sum()))
    out['typed_minus_naive_common_ci']=compare(preds['typed_common'],preds['naive_common'])
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
