from pathlib import Path
import numpy as np
from h1_pilot import minutes, features, predict, sha, CUT_SHA, stamp, ba, interval
def main():
    p=Path('exotic54/private_predictions.npz')
    assert sha(p)==CUT_SHA
    with np.load(p) as n:t,y,q,prior=[n[key] for key in ('t','y','cut','prior')]
    assert np.all(t<stamp(2022))
    x,ok,_=minutes('input',t)
    a,_=features(x,True)
    base=np.c_[abs(x).sum(1),x.sum(1),12-np.max(np.where(x!=0,np.arange(1,13),0),axis=1)]
    x=np.c_[base,a]
    ii=q.copy(); pp=q.copy(); ff=q.copy()
    for year in range(2018,2022):
        te=(t>=stamp(year))&(t<stamp(year+1))&ok
        tr=(t<stamp(year)-20*86400)&ok
        m=x[tr].mean(0);sd=x[tr].std(0);sd[sd==0]=1
        z=(x[tr]-m)/sd; w=(x[te]-m)/sd
        delta=y[tr]-q[tr]; c=delta.mean()
        slope=np.linalg.solve(z.T@z+100*np.eye(z.shape[1]),z.T@(delta-c))
        ii[te]=np.clip(q[te]+c,0,1)
        pp[te]=np.clip(q[te]+w@slope,0,1)
        ff[te]=np.clip(q[te]+c+w@slope,0,1)
        print(year,'adjustment_bp',round(float(c)*10000,4))
    np.testing.assert_allclose(ff,predict(y,q,t,x,ok),atol=1e-14,rtol=0)
    ms=t>=stamp(2018)
    yy=y[ms]; tt=t[ms]; pp0=prior[ms]; ref=(q[ms]>=pp0)==yy
    assert len(yy)==35040 and ms.sum()==ok[ms].sum()
    assert round(ba(yy,ref),3)==56.282 and round(ba(yy,(ff[ms]>=pp0)==yy),3)==55.712
    mons=tt.astype('datetime64[s]').astype('datetime64[M]')
    for name,p in [('cut',q),('intercept',ii),('slopes',pp),('full',ff)]:
        hit=(p[ms]>=pp0)==yy
        d=hit.astype(int)-ref
        print(name,ba(yy,hit),'brier',np.mean((p[ms]-yy)**2),
              'recalls',[(hit[yy==k].mean()*100) for k in (0,1)],
              'flips',[(int(((yy==k)&(d==1)).sum()),int(((yy==k)&(d==-1)).sum())) for k in (0,1)],
              'ci',interval(yy,d,mons),
              'annual',[round(ba(yy[j],hit[j]),4) for yr in range(2018,2022) if (j:=(tt>=stamp(yr))&(tt<stamp(yr+1))).any()])
    flips=(ff[ms]>=pp0)!=(q[ms]>=pp0)
    io=(ii[ms]>=pp0)!=(q[ms]>=pp0)
    print('shared_flips',int((flips&io).sum()),int(flips.sum()),int(io.sum()))
if __name__=='__main__':main()
