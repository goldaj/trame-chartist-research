from datetime import datetime,timedelta,timezone
from zoneinfo import ZoneInfo
from pathlib import Path
import numpy as np
import hashlib,sys,json
H=3600
def y0(y):return int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def check(f,h):assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h
def sig(x):return 1/(1+np.exp(-x))
def group(o,events):
    i=np.searchsorted(events,o,side='left')-1
    a=np.where(i>=0,(o-events[i])//H,100000)
    return np.select([(a>=1)&(a<=6),(a>=7)&(a<=24),(a>=25)&(a<=72)],[1,2,3],0)
assert group(np.arange(74)*H,np.array([0]))[[0,1,6,7,24,25,72,73]].tolist()==[0,1,1,2,2,3,3,0]
def measure(t,y,a,b,p,q):
    E=np.column_stack(((~a&b)&~y,(a&~b)&~y,(~a&b)&y,(a&~b)&y))
    # a and b are correctness indicators rather than direction.
    r=E.sum(axis=0);n=np.array([(~y).sum(),y.sum()])
    effect=lambda r,n:50*((r[...,0]-r[...,1])/n[...,0]+(r[...,2]-r[...,3])/n[...,1])
    g=(t//(168*H)).astype(int);g-=g.min()
    sums=np.stack([np.bincount(g,weights=x,minlength=g.max()+1) for x in [*E.T,~y,y]],axis=1)
    rng=np.random.default_rng(17);z=sums[rng.integers(0,len(sums),size=(999,len(sums)))].sum(axis=1)
    CI=np.quantile(effect(z[:,:4],z[:,4:]),[.025,.975])
    ba=lambda a:50*(a[y].mean()+a[~y].mean())
    return dict(n=len(t),cut=ba(a),arm=ba(b),delta=float(effect(r,n)),CI95=CI.tolist(),repair_harm_by_negative_positive_class=r.tolist(),relative_brier_delta=float(np.mean((q-y)**2-(p-y)**2)))
def main(index,base):
    check(index,'3b4d82d37097647047c15f90980872359fdfc4b4b933d82f728eb50cb2434d29')
    check(base,'ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546')
    r=json.loads(Path(index).read_text())['rows']; assert len(r)==60
    times=[datetime.fromisoformat(x['nominal_utc']) for x in r]
    tz=ZoneInfo('America/New_York')
    with np.load(base,allow_pickle=False) as f:t,y,prior,p=(f[k] for k in ('t','y','prior','cut'))
    y=y.astype(bool);o=t-H
    assert t.max()<y0(2022) and (np.diff(t)>0).all() and (np.diff(t)%H==0).all()
    assert (t%H==0).all() and (p>0).all() and (p<1).all()
    assert (prior>0).all() and (prior<1).all()
    logit=lambda x:np.log(x/(1-x))
    z=np.clip(logit(p)-logit(prior),-20,20)
    train=t<y0(2020);a=(p>prior)==y
    out={}
    for name,q in [('actual',times),('shift7',[(x.astimezone(tz)+timedelta(days=7)) for x in times])]:
        g=group(o,np.array(sorted(int(x.timestamp()) for x in q)))
        beta=np.zeros(4)
        for k in range(1,4):
            i=(g==k)&train
            for _ in range(24):
                pr=sig(z[i]+beta[k])
                beta[k]-=(np.sum(pr-y[i])+20*beta[k])/(np.sum(pr*(1-pr))+20)
        b=np.where(g>0,z+beta[g]>0,p>prior)==y
        assert np.all(a[g==0]==b[g==0])
        out[name]=dict(train_counts=np.bincount(g[train],minlength=4).tolist(),beta=beta.tolist(),evaluation={})
        for label,j in [('2020',(t>=y0(2020))&(t<y0(2021))),('2021',t>=y0(2021)),('pooled',~train)]:
            out[name]['evaluation'][label]=dict(active=int((g[j]>0).sum()),**measure(t[j],y[j],a[j],b[j],sig(z[j]),sig(z[j]+beta[g[j]])))
    print(json.dumps(out,indent=2))
if __name__=='__main__':main(*sys.argv[1:])
