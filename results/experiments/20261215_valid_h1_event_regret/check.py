from pathlib import Path
import numpy as np
from hashlib import sha256
import sys,json
H=3600
def read(name,sha):
    p=Path(sys.argv[1])/name/'private_predictions.npz'
    assert sha256(p.read_bytes()).hexdigest()==sha
    return dict(np.load(p))
a=read('exotic54','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546')
b=read('exotic115','a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01')
for k in ('t','y','prior','cut'):np.testing.assert_array_equal(a[k],b[k])
t=a['t'];origin=t-H;y=a['y'].astype(bool)
assert len(t)==43800 and np.all(t%H==0) and np.all(np.diff(t)>0) and max(t)<1640995200
p=a['prior'];base=a['cut'];alt=b['min5']
dx=(base>p)!=(alt>p)
def choose(hist,corr,orig,delay=0,days=None):
    end=orig-H-delay*H
    h=np.searchsorted(hist,end,side='right')
    l=np.maximum(0,h-8) if days is None else np.searchsorted(hist,end-days*24*H,side='right')
    acc=np.r_[0,np.cumsum(corr.astype(int))]
    good=(h-l>=8)&(4*(acc[h]-acc[l])>=3*(h-l))
    assert np.all(hist[np.maximum(0,h[h>0]-1)]<=end[h>0])
    age=np.where(h>0,orig-hist[np.minimum(l,len(hist)-1)],np.nan)
    return good,age
hist=t[dx];corr=((alt>p)==y)[dx]
i=len(hist)//2
ot=np.array([hist[i]+H])
alter=np.where(hist>ot[0]-H,~corr,corr)
np.testing.assert_array_equal(choose(hist,corr,ot)[0],choose(hist,alter,ot)[0])
arms={k:choose(hist,corr,origin,delay=d,days=s) for k,d,s in [('events',0,None),('stale24h',24,None),('calendar7d',0,7)]}
out={}
for yr in (2020,2021):
    m=origin.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
    obs=origin[m]; Y=y[m]; P=p[m];base0=base[m]; alt0=alt[m]
    _,g=np.unique((obs+3*24*H)//(7*24*H),return_inverse=True)
    wt=np.where(Y,.5/sum(Y),.5/sum(~Y))
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],1)
    rng=np.random.default_rng(20261215)
    ix=rng.integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    assert (ds>0).all()
    base_hit=(base0>P)==Y
    R=dict(n=len(obs),disagree=int(sum(dx[m])),base_ba=float(wt@base_hit),base_brier=float(np.mean((base0-Y)**2)))
    for k,(gated,age) in arms.items():
        use=gated[m]&dx[m]
        q=np.where(use,alt0,base0)
        hit=(q>P)==Y;diff=hit.astype(int)-base_hit.astype(int)
        assert np.all((diff!=0)==use)
        num=np.stack([np.bincount(g,weights=diff*Y),np.bincount(g,weights=diff*~Y)],1)
        R[k]=dict(ba=float(wt@hit),brier=float(np.mean((q-Y)**2)),fix=int(sum(diff==1)),harm=int(sum(diff==-1)),
                  age_h=np.quantile(age[m][use]/H,[.1,.5,.9]).tolist() if np.any(use) else [],
                  pp95=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out[yr]=R
print(json.dumps(out,indent=2))
