from pathlib import Path
from statistics import median
from hashlib import sha256
from datetime import date
import json,sys
HASH={
'SOFR':'9a71daf472477ca49beb0204206200c7bc8373b019bba0518fccbda8b3a2e471',
'BGCR':'4419bdc8660de8063017695b8335bcb005dd10f1660784770bcd93912035db44',
'TGCR':'401c32f79eb576c5d778d146b7fdecfcfdb8d703a8ab54390ee133efc8f94dd2'}
def run(p):
    data={}
    for s,h in HASH.items():
        raw=(p/f'{s.lower()}.json').read_bytes();assert sha256(raw).hexdigest()==h
        q={}
        for r in json.loads(raw)['refRates']:
            d=date.fromisoformat(r['effectiveDate'])
            assert date(2021,10,1)<=d<=date(2021,12,31) and d not in q and r['type']==s and d.weekday()<5
            v=tuple(round(100*r[k]) for k in ('percentPercentile1','percentPercentile25','percentRate','percentPercentile75','percentPercentile99'))
            assert sorted(v)==list(v) and r['volumeInBillions']>0
            q[d]=(*v,r['volumeInBillions'],r['revisionIndicator'])
        data[s]=q
    dates=sorted(set.intersection(*(set(q) for q in data.values())))
    print('common',len(dates),'total',*[len(q) for q in data.values()])
    allz={}
    for s in HASH:
        a=[data[s][d] for d in dates]
        rr=[v[-1] for v in a];b=[v[2] for v in a];t=[v[4]-v[2] for v in a];i=[v[3]-v[1] for v in a]
        allz[s]=(b,t,i)
        print(s,'flags',sum(bool(v) for v in rr),'med rate distinct',len(set(b)),'tail distinct',len(set(t)),'tail min med max',min(t),median(t),max(t),'IQR',min(i),median(i),max(i),'tail only moves',sum(t[j]!=t[j-1] and b[j]==b[j-1] for j in range(1,len(a))), 'dates gap weekdays',sum((dates[j]-dates[j-1]).days>3 for j in range(1,len(a))))
    for u,v in [('SOFR','BGCR'),('BGCR','TGCR')]:
        print(u,v,'n differences',*[sum(a!=b for a,b in zip(x,y)) for x,y in zip(allz[u],allz[v])])
if __name__=='__main__':run(Path(sys.argv[1]))
