from datetime import date,timedelta
from pathlib import Path
from hashlib import sha256
import json,sys
D=timedelta(days=1)
HOL={date.fromisoformat('2019-'+z) for z in ('01-01','01-21','02-18','04-19','05-27','07-04','09-02','10-14','11-11','11-28','12-25')}|{date(2020,1,1)}
EARLY={date.fromisoformat('2019-'+z) for z in ('04-18','05-24','07-03','11-29','12-24','12-31')}
def session(t,h):
    t+=D
    while t.weekday()>=5 or t in h:t+=D
    return t
def go(p):
    raw=p.read_bytes()
    assert sha256(raw).hexdigest()=='8ef5f77a6bcf145b83ffc3600beffc1f96ee7d3be17ce16d892a7bcb78926c60'
    q={}
    for r in json.loads(raw)['refRates']:
        d=date.fromisoformat(r['effectiveDate'])
        assert d not in q and d.year==2019 and r['type']=='SOFR'
        c=round(r['percentRate']*100)
        sub=[r['percentPercentile'+k] for k in ('1','25','75','99')]
        assert r['volumeInBillions']>0
        if all(z=='NA' for z in sub):q[d]=(c,None,None,r['revisionIndicator'])
        else:
            assert all(isinstance(z,(int,float)) for z in sub)
            a,b,e,f=map(lambda z:round(z*100),sub)
            assert a<=b<=c<=e<=f
            q[d]=(c,f-c,e-b,r['revisionIndicator'])
    start=date(2019,1,1)
    expected={start+k*D for k in range(365) if (start+k*D).weekday()<5}-HOL
    assert set(q)==expected and EARLY<=set(q)
    dates=sorted(q)
    counts=[[0]*6 for _ in range(4)]
    for d,e in zip(dates,dates[1:]):
        a=q[d][0]!=q[e][0];paired=q[d][1] is not None and q[e][1] is not None
        b,c=(paired and q[d][i]!=q[e][i] for i in (1,2))
        v=counts[(e.month-1)//3]
        for j,k in enumerate((True,paired,a,b,c,b and not a)):v[j]+=k
    print('full',len(dates),'flags',sum(bool(v[-1]) for v in q.values()),
      'max early error days',max((session(d,HOL)-session(d,set())).days for d in dates),
      'dates with early gate',sum(session(d,HOL)!=session(d,set()) for d in dates))
    print('missing distribution',[str(d) for d in dates if q[d][1] is None]);print('n paired rate tail iqr tail_without_rate quarters',counts)
if __name__=='__main__':go(Path(sys.argv[1]))
