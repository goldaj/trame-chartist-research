import hashlib, json, zipfile, re, sys
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import pandas as pd
from scipy.special import expit, logit
from scipy.optimize import brentq
T=10**8
NAMES=['cut','first','terminal','reverse']
def dig(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def hit(s):
    v=np.cumsum(s); h=np.flatnonzero(np.abs(v)>=T)
    return int(np.sign(v[h[0]])) if h.size else 0
assert [hit(x) for x in ([T,-2*T],[-2*T,T],[T-1])]==[1,-1,0]
def read(p,start):
    with zipfile.ZipFile(p) as z:
        a=pd.read_csv(z.open(z.namelist()[0]),header=None,dtype={2:str},usecols=range(8))
    ts=a[5].to_numpy(); ix=a[0].to_numpy()
    assert start*1000<=ts[0]<=ts[-1]<(start+86400)*1000 and (np.diff(ts)>=0).all() and (np.diff(ix)>0).all()
    assert a[6].isin([True,False]).all()
    ok=((a[1]>0)&(a[3]>=0)&(a[4]>=0)).to_numpy()
    # Parse integer satoshis without floating-point rounding.
    parts=a[2].str.extract(r'^(\d+)(?:\.(\d{1,8}))?$')
    q=parts[0].astype('int64').to_numpy()*T+parts[1].fillna('').str.pad(8,side='right',fillchar='0').astype('int64').to_numpy()
    ok &= q>0
    q=(q*np.where(a[6].to_numpy(),-1,1))[ok]
    m=(ts[ok]//60000)-start//60
    spans=np.r_[0,np.flatnonzero(np.diff(m))+1,len(m)]
    feat={}
    for l,r in zip(spans[:-1],spans[1:]):
        s=q[l:r]; net=int(s.sum())
        feat[int(m[l])]=[hit(s),int(np.sign(net)) if abs(net)>=T else 0,hit(s[::-1])]
    return feat,int((~ok).sum())
def ba(correct,y):
    if not (y.any() and (~y).any()):return np.full(correct.shape[1],np.nan)
    return 50*(correct[y].mean(axis=0)+correct[~y].mean(axis=0))
def run(folder,ref,pins):
    ref=Path(ref)
    assert dig(ref)=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(ref,allow_pickle=False) as z:
        t,y,cut,prior=(z[k] for k in ('t','y','cut','prior'))
    assert t.max()<1640995200 and np.all(np.diff(t)>0)
    assert np.all((cut>0)&(cut<1)&(prior>0)&(prior<1))
    refs=dict(zip(t,zip(y,logit(cut)-logit(prior))))
    rows=[]; provenance=[]
    for sha,name in map(str.split,Path(pins).read_text().splitlines()):
        f=Path(folder)/name
        assert dig(f)==sha
        day=re.search(r'2019-\d\d-\d\d',name).group()
        d=int(datetime.fromisoformat(day).replace(tzinfo=timezone.utc).timestamp())
        feats,invalid=read(f,d)
        provenance.append(dict(date=day,digest=sha,minutes=len(feats),invalid=invalid))
        for o in range(1,24):
            end=o*60-5
            w=[feats.get(k) for k in range(end-12,end)]
            if None in w:continue
            u,b=refs[d+(o+1)*3600]
            rows.append([int(day[5:7]),u,b,*np.mean(w,axis=0)])
    A=np.array(rows); train=A[:,0]<=6; mon=~train; yy=A[:,1].astype(bool)
    X=A[:,3:]; B=A[:,2]; coeff=[]
    for x in X.T:
        x=x[train]; b=B[train]; u=yy[train].astype(int)
        coeff.append(brentq(lambda w:np.dot(x,expit(b+w*x)-u)+2*w,-1000,1000))
    p=np.column_stack([B,B[:,None]+X*np.array(coeff)])>0
    y=yy[mon]; correct=p[mon]==y[:,None]; base=correct[:,[0]]
    bs=ba(correct,y); m=A[mon,0]; days=np.unique(m)
    rng=np.random.default_rng(1213);samples=[]
    for draw in rng.choice(days,(2000,len(days))):
        ii=np.concatenate([np.flatnonzero(m==i) for i in draw])
        z=ba(correct[ii],y[ii]);samples.append([z[1]-z[2],z[1]-z[3],z[1]-z[0]])
    print(json.dumps(dict(n_train=int(train.sum()),n_mon=int(mon.sum()),monitor_positive=int(y.sum()),blocks=len(days),provenance=provenance,
      coefficient=dict(zip(NAMES[1:],coeff)),ba=dict(zip(NAMES,bs)),
      repairs=dict(zip(NAMES,np.sum(correct&~base,axis=0).tolist())),harms=dict(zip(NAMES,np.sum(~correct&base,axis=0).tolist())),
      contrasts_order=['first-terminal','first-reverse','first-cut'],
      contrasts=[bs[1]-bs[2],bs[1]-bs[3],bs[1]-bs[0]],ci95=np.nanpercentile(samples,[2.5,97.5],axis=0).T.tolist()),indent=2))
if __name__=='__main__':run(*sys.argv[1:])
