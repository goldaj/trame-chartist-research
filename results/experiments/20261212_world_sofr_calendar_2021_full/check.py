from datetime import date,timedelta
from pathlib import Path
from hashlib import sha256
import json,sys
D=timedelta(days=1)
SIFMA={date.fromisoformat('2021-'+z) for z in ('01-01','01-18','02-15','05-31','07-05','09-06','10-11','11-11','11-25','12-24')}
HOL=SIFMA|{date(2021,4,2)}
EARLY={date.fromisoformat('2021-'+z) for z in ('05-28','07-02','11-26','12-23','12-31')}
def session(t,h):
    t+=D
    while t.weekday()>=5 or t in h:t+=D
    return t
def go(p):
    raw=p.read_bytes()
    assert sha256(raw).hexdigest()=='1d81e7212f3791a9691e77d552bc933b17b1aacdf11a0200a056961e60c3f8cd'
    q={}
    entries=json.loads(raw)['refRates']
    q4=p.with_name('sofrQ4.json')
    if q4.exists():
        r4=q4.read_bytes();assert sha256(r4).hexdigest()=='9a71daf472477ca49beb0204206200c7bc8373b019bba0518fccbda8b3a2e471'
        assert [x for x in entries if x['effectiveDate']>='2021-10-01']==json.loads(r4)['refRates']
        print('Q4 exact match',len(json.loads(r4)['refRates']))
    for r in entries:
        d=date.fromisoformat(r['effectiveDate'])
        assert d not in q and d.year==2021 and r['type']=='SOFR'
        c=round(r['percentRate']*100)
        sub=[r['percentPercentile'+k] for k in ('1','25','75','99')]
        assert r['volumeInBillions']>0
        if all(z=='NA' for z in sub):q[d]=(c,None,None,r['revisionIndicator'])
        else:
            assert all(isinstance(z,(int,float)) for z in sub)
            a,b,e,f=map(lambda z:round(z*100),sub)
            assert a<=b<=c<=e<=f
            q[d]=(c,f-c,e-b,r['revisionIndicator'])
    start=date(2021,1,1)
    expected={start+k*D for k in range(365) if (start+k*D).weekday()<5}-HOL
    assert set(q)==expected and EARLY<=set(q)
    dates=sorted(q)
    counts=[[0]*6 for _ in range(4)]
    for d,e in zip(dates,dates[1:]):
        a=q[d][0]!=q[e][0];paired=q[d][1] is not None and q[e][1] is not None
        b,c=(paired and q[d][i]!=q[e][i] for i in (1,2))
        v=counts[(e.month-1)//3]
        for j,k in enumerate((True,paired,a,b,c,b and not a)):v[j]+=k
    print('Juneteenth present',date(2021,6,18) in q, 'Good Friday present',date(2021,4,2) in q, 'admissible by 2022',sum(session(d,HOL)+D<date(2022,1,1) for d in dates))
    print('full',len(dates),'flags',sum(bool(v[-1]) for v in q.values()),
      'max early error days',max((session(d,HOL)-session(d,set())).days for d in dates),
      'dates with early gate',sum(session(d,HOL)!=session(d,set()) for d in dates))
    print('missing distribution',[str(d) for d in dates if q[d][1] is None]);print('n paired rate tail iqr tail_without_rate quarters',counts)
if __name__=='__main__':go(Path(sys.argv[1]))
