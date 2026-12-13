from datetime import datetime,timezone
from pathlib import Path
import numpy as np
import sys,hashlib,json
H=3600
def y0(y):return int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def ba(a,y):return 50*(a[y].mean()+a[~y].mean())
def measure(t,y,a,m,gate):
    w=np.where(y,50/y.sum(),50/(~y).sum())
    wrong=~a
    signed=np.where(wrong,1,-1)*m
    _,g=np.unique((t-4*24*H)//(168*H),return_inverse=True)
    cats=np.stack([np.bincount(g,weights=x,minlength=g.max()+1) for x in [signed*(~y),signed*y,~y,y]],axis=1)
    rng=np.random.default_rng(17);z=cats[rng.integers(0,len(cats),size=(999,len(cats)))].sum(axis=1)
    b=a^(m & gate)
    return dict(n=len(t),active=int(m.sum()),repairs_unlocked=int((m&wrong).sum()),harms_unlocked=int((m&a).sum()),
        base=ba(a,y),gated=ba(b,y),ungated=ba(a^m,y),positive_margin_error_mass=float(w@(m&wrong)),
        share_of_errors=float((w@(m&wrong))/(w@wrong)),oracle=float(w@(a|(m&wrong))),
        ungated_diff_CI95=np.quantile(50*(z[:,0]/z[:,2]+z[:,1]/z[:,3]),[.025,.975]).tolist())
def main(file):
    assert hashlib.sha256(Path(file).read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(file,allow_pickle=False) as f:t,y,prior,p=(f[k] for k in ('t','y','prior','cut'))
    y=y.astype(bool);a=(p>prior)==y;train=t<y0(2020)
    assert t.max()<y0(2022) and (t%H==0).all() and (np.diff(t)>0).all()
    assert np.all((p>0)&(p<1)&(prior>0)&(prior<1))
    logit=lambda x:np.log(x/(1-x))
    # Knuth multiplicative mix: use high bits, not hour modulo five alone.
    h=((((t-H)//H).astype('uint64')*np.uint64(2654435761))%np.uint64(2**32)).astype(float)/2**32
    out={}
    for name,l in [('logit',abs(logit(p)-logit(prior))),('gap',abs(p-prior)),('hash',h)]:
        cuts=np.quantile(l[train],[.2,.4,.6,.8]); q=np.searchsorted(cuts,l,side='right')
        m=q==0; w=np.where(y[train],50/y[train].sum(),50/(~y[train]).sum())
        risk=float((w@(m[train]&~a[train]))/(w@m[train]));gate=risk>.5
        R={}
        for label,j in [('2020',(t>=y0(2020))&(t<y0(2021))),('2021',t>=y0(2021)),('pooled',~train)]:
            wc=np.where(y[j],50/y[j].sum(),50/(~y[j]).sum())
            error_by_bin=[float(wc@((q[j]==k)&~a[j])) for k in range(5)]
            R[label]=dict(**measure(t[j],y[j],a[j],m[j],gate),
                  counts_by_bin=np.bincount(q[j],minlength=5).tolist(),error_weights_by_bin=error_by_bin)
        out[name]=dict(cuts=cuts.tolist(),gate=gate,train_risk=risk,monitor=R)
    print(json.dumps(out,indent=2))
if __name__=='__main__':main(sys.argv[1])
