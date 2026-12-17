"""Fixed-source BTC adjacent range geometry. Uses no year beyond 2021."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.special import expit, logit
from scipy.optimize import minimize

root=Path(sys.argv[1])
def at(y): return np.datetime64(f'{y}-01-01','s').astype('int64')
def parse():
    annual=[]
    for year in range(2016,2022):
        p=root/'input'/f'BTCUSD_bitstamp_1min_{year}.csv.gz'
        g=pd.read_csv(p,usecols=['datetime_utc','open','high','low','close'])
        g['t']=pd.to_datetime(g.pop('datetime_utc'),utc=True).astype('int64')//10**9
        assert (g['t'].diff().iloc[1:]>0).all() and (g['t']%60==0).all()
        assert g['t'].min()>=at(year) and g['t'].max()<at(year+1)
        assert np.isfinite(g).all().all() and (g['low']>0).all()
        assert (g['low']<=g['high']).all()
        annual.append(g)
    return pd.concat(annual,ignore_index=True)
def bank(sub, step):
    p=root/sub/'private_predictions.npz'
    z=np.load(p)
    if step==3600:
        assert hashlib.sha256(p.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
    else:
        h=hashlib.sha256()
        for k in z.files:h.update(k.encode());h.update(z[k].tobytes())
        assert h.hexdigest()=='9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0'
    return z
def run(g,sub,key,step,block):
    a=g.groupby(g['t']//step*step).agg(open=('open','first'),high=('high','max'),low=('low','min'),close=('close','last'),n=('t','size'))
    a=a[a.n==step//60]
    z=bank(sub,step);t=z['t'];assert t.min()>=at(2017) and t.max()<at(2022)
    # Forecast origin is target close minus one horizon; no feature from the target.
    eligible=np.isin(t-2*step,a.index)&np.isin(t-3*step,a.index)
    t=t[eligible]; y=z['y'][eligible].astype(bool)
    old=z[key][eligible]>z['prior'][eligible]
    shift=logit(np.clip(z[key][eligible],1e-8,1-1e-8))-logit(np.clip(z['prior'][eligible],1e-8,1-1e-8))
    assert np.array_equal(old,shift>0)
    late=a.loc[t-2*step];early=a.loc[t-3*step]
    r1=np.log(early.high.to_numpy()/early.low.to_numpy());r2=np.log(late.high.to_numpy()/late.low.to_numpy())
    signed1=np.sign(early.close.to_numpy()-early.open.to_numpy());signed2=np.sign(late.close.to_numpy()-late.open.to_numpy())
    joined=np.log(np.maximum(early.high.to_numpy(),late.high.to_numpy())/np.minimum(early.low.to_numpy(),late.low.to_numpy()))
    alpha=(np.hypot(r1,r2)-joined)/(np.sqrt(2)-1)
    X=np.column_stack([r1,r2,signed1,signed2,signed1*signed2])
    tr=t<at(2020); te=~tr
    def fit(cols):
        mu=cols[tr].mean(0);sd=cols[tr].std(0)
        cols=np.column_stack([np.ones(len(t)),(cols-mu)/np.where(sd>0,sd,1)])
        A=cols[tr]; yy=y[tr].astype(float); off=shift[tr]
        def fun(b):
            q=off+A@b
            return np.logaddexp(0,q).sum()-yy@q+b[1:]@b[1:]/2, A.T@(expit(q)-yy)+np.r_[0,b[1:]]
        res=minimize(fun,np.zeros(A.shape[1]),jac=True,method='L-BFGS-B',options={'ftol':1e-12})
        assert res.success,res.message
        return shift+cols@res.x>0,res.x.tolist()
    def bal(p,m): return 50*(p[m&y].mean()+(~p[m&~y]).mean())
    rng=np.random.default_rng(31217)
    def metric(p):
        d=(p==y).astype(float)-(old==y).astype(float)
        g=[te,(t>=at(2020))&(t<at(2021)),t>=at(2021)]
        out=[dict(n=int(m.sum()),score=float(bal(p,m)),baseline=float(bal(old,m)),
                  repairs=int((m&(d>0)).sum()),harms=int((m&(d<0)).sum())) for m in g]
        dy=d[te]; yy=y[te]
        idx=(rng.integers(len(dy),size=(2048,-(-len(dy)//block),1))+np.arange(block))%len(dy)
        idx=idx.reshape(2048,-1)[:,:len(dy)]
        v=dy[idx]; yp=yy[idx]
        ci=np.quantile(50*((v*yp).sum(1)/yp.sum(1)+(v*~yp).sum(1)/(~yp).sum(1)),[.025,.975])
        return dict(panel=out,paired_ci=ci.tolist())
    out=dict(eligible=int(eligible.sum()),eligible_train=int(tr.sum()),positive_alpha_monitor=float((alpha[te]>0).mean()))
    for name,F in [('ranges',X),('signed_alpha',np.c_[X,alpha]),('clipped_alpha',np.c_[X,np.maximum(alpha,0)])]:
        p, b=fit(F);out[name]=metric(p)|dict(coeff=b)
    return out
if __name__=='__main__':
    g=parse()
    print(json.dumps(dict(H1=run(g,'exotic115','cut',3600,168),J1=run(g,'daily39','additive',86400,7)),indent=2))
