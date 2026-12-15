from pathlib import Path
from hashlib import sha256
import sys
p0=Path(sys.argv[3])
assert sha256(p0.read_bytes()).hexdigest()=="72d40d5b555e6190be371ab63d31d344b9c07c64c0661ed3d3f643aadc4f097f"
exec(compile(p0.read_text().split('\ndef encode(',1)[0],str(p0),'exec'))
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression,Ridge
PINS.update({2017:'4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e',
      2018:'5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822',
      2019:'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c'})
def rwindow(book,t0):
    tt=t0-M*np.arange(12,0,-1)
    assert tt[-1]==t0-M and tt[0]==t0-H
    v=np.array([book.get(int(k),np.nan) for k in tt]).reshape(4,3)
    return np.r_[v.sum(1),np.abs(v).sum(1)]
toy={m:float(m) for m in range(0,20*M,M)}
np.testing.assert_equal(rwindow(toy,15*M),rwindow({**toy,15*M:1e90,16*M:1e100},15*M))
book={}
for yr in range(2017,2022):book.update(bank(yr))
X=np.asarray([rwindow(book,k) for k in o])
finite=np.isfinite(X).all(1)
AMPCUT=1546300800;CALCUT=1577836800
close={}
for yr in (2017,2018):
    f=Path(sys.argv[1])/f'BTCUSD_bitstamp_1min_{yr}.csv.gz'
    assert sha256(f.read_bytes()).hexdigest()==PINS[yr]
    d=pd.read_csv(f,usecols=['datetime_utc','close'])
    tt=pd.to_datetime(d.datetime_utc,utc=True).to_numpy(dtype='datetime64[s]').astype(int)
    ix=(tt%H==3540)&(tt+60<AMPCUT)
    close.update(zip(tt[ix]+60,np.log(d.close.to_numpy()[ix])))
amp=np.full(len(o),np.nan)
for i in np.flatnonzero((o>=1483228800)&(t<AMPCUT)):
    if t[i] in close and o[i] in close:
        amp[i]=abs(close[t[i]]-close[o[i]])
tr=finite&np.isfinite(amp)&(t<AMPCUT)
cal=finite&(o>=AMPCUT)&(t<CALCUT)
assert tr.sum()>15000 and cal.sum()>8000 and np.all(t[tr]<min(o[cal]))
year=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
y0=j['y'].astype(bool); p=j['prior'];base=j['cut']
mu=StandardScaler().fit(X[tr]);F=np.zeros_like(X);F[finite]=mu.transform(X[finite])
def W(Y):return np.where(Y,.5/Y.mean(),.5/(1-Y.mean()))
def coded(Y):
    freq=np.median(amp[tr&(amp>0)])
    B=np.minimum(np.arcsinh(amp[tr]/freq),3)
    R=B.copy()
    ym=o[tr].astype('datetime64[s]').astype('datetime64[M]')
    V=Y[tr];rng=np.random.default_rng(20261215)
    for m in np.unique(ym):
        for v in (False,True):
            ix=np.flatnonzero((ym==m)&(V==v));R[ix]=rng.permutation(R[ix])
    D={};side={}
    for name,q in [('sign',np.ones(len(B))),('amplitude',B),('shifted',R)]:
        mod=Ridge(alpha=1.).fit(F[tr],np.where(V,q,-q),sample_weight=W(V))
        s=mod.predict(F)[:,None]
        calmod=LogisticRegression(C=1.,max_iter=1000,tol=1e-10).fit(s[cal],Y[cal],sample_weight=W(Y[cal]))
        L=calmod.decision_function(s)
        a0=base.copy()
        ok=finite
        a0[ok]=expit(logit(base[ok])+.25*(L[ok]-calmod.intercept_[0]))
        D[name]=a0
        side[name]=expit(L)
    return D,side,float(freq)
D,side,med=coded(y0)
D1,_,_=coded(np.where(o>=CALCUT,~y0,y0))
for name in D:np.testing.assert_equal(D[name],D1[name])
out=dict(train=int(sum(tr)),calibration=int(sum(cal)),median_bps=1e4*med,years={})
for yr in (2020,2021):
    m=year==yr;Y=y0[m];P0=p[m];B0=base[m];h=(B0>P0)==Y;w=np.where(Y,.5/sum(Y),.5/sum(~Y))
    _,g=np.unique((o[m]+3*86400)//604800,return_inverse=True)
    b=np.random.default_rng(20261215).integers(g.max()+1,size=(4096,g.max()+1))
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)[b].sum(1)
    r=dict(n=len(Y),qualified=int(sum(m&finite)),base=float(w@h),base_brier=float(np.square(B0-Y).mean()))
    for name,a0 in D.items():
        q=a0[m];Q=side[name][m]; f=finite[m]
        hit=(q>P0)==Y;d=hit.astype(int)-h.astype(int)
        num=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)[b].sum(1)
        w0=np.where(Y[f],.5/sum(Y[f]),.5/sum(~Y[f]))
        r[name]=dict(ba=float(w@hit),brier=float(np.square(q-Y).mean()),fix=int(sum(d==1)),harm=int(sum(d==-1)),
                     pp95=(100*np.quantile((num/den).mean(1),[.025,.975])).tolist(),
                     alone=float(w0@((Q[f]>.5)==Y[f])),alone_brier=float(np.square(Q[f]-Y[f]).mean()))
    out['years'][yr]=r
print(json.dumps(out,indent=2))
