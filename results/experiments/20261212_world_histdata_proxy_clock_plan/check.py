from datetime import datetime,timedelta,timezone
from zoneinfo import ZoneInfo
from pathlib import Path
import csv,json,math,random,statistics,sys

UTC=timezone.utc
DAYS=('2021-01-11','2021-03-22','2021-07-12','2021-11-03')
NAMES=('fixed_est','new_york','zurich_minus_six')
def transform(s,key):
    if key=='fixed_est':return (s+timedelta(hours=5)).replace(tzinfo=UTC)
    if key=='new_york':return s.replace(tzinfo=ZoneInfo('America/New_York')).astimezone(UTC)
    return (s+timedelta(hours=6)).replace(tzinfo=ZoneInfo('Europe/Zurich')).astimezone(UTC)
one=timedelta(minutes=1)
def returns(d):return {t:math.log(v/d[t-one]) for t,v in d.items() if t-one in d}
def summarize(raw,ref):
    ref=returns(ref)
    data={name:returns({transform(t,name):v for t,v in raw.items()}) for name in NAMES}
    out={}
    for day in DAYS:
        prefix=datetime.fromisoformat(day).replace(tzinfo=UTC)
        lo=prefix+timedelta(hours=14,minutes=30);hi=prefix+timedelta(hours=19)
        key=sorted(set(ref).intersection(*data.values()))
        key=[k for k in key if lo<=k<hi and ref[k] and all(data[m][k]!=0 for m in NAMES)]
        models={}; offsets={}
        for m in NAMES:
            wall=datetime.fromisoformat(day+'T10:00:00')
            delay=int((transform(wall,m)-wall.replace(tzinfo=UTC)).total_seconds()//3600)
            offsets[m]=delay
            if len(key)<120:continue
            a=[ref[k] for k in key];b=[data[m][k] for k in key]
            if min(statistics.pvariance(a),statistics.pvariance(b))>0:models[m]=statistics.correlation(a,b)
        by_offset={}
        for m,v in models.items():
            previous=by_offset.setdefault(offsets[m],v)
            assert abs(v-previous)<1e-12
        order=sorted(by_offset,key=by_offset.get,reverse=True)
        advantage=(by_offset[order[0]]-by_offset[order[1]]) if len(order)>1 else None
        out[day]=dict(n=len(key),offsets_to_utc=offsets,rho=models,lead=advantage,
            qualifying_offset=order[0] if advantage is not None and advantage>=.10 else None)
    return out
def store_unique(d,k,v):
    if k in d or not math.isfinite(v) or v<=0:raise ValueError('duplicate or invalid close')
    d[k]=v
def load(a,b):
    raw={};ref={}
    with Path(a).open() as f:
        for row in csv.reader(f,delimiter=';'):
            if not row:continue
            assert len(row)==6
            dt=datetime.strptime(row[0],'%Y%m%d %H%M%S')
            assert dt.second==0 and dt.date().isoformat() in DAYS
            store_unique(raw,dt,float(row[4]))
    with Path(b).open() as f:
        for row in csv.DictReader(f):
            dt=datetime.fromisoformat(row['open_time_utc'].replace('Z','+00:00'))
            assert dt.utcoffset()==timedelta(0) and dt.second==dt.microsecond==0 and dt.date().isoformat() in DAYS
            store_unique(ref,dt,float(row['close']))
    return raw,ref
def fixture():
    rng=random.Random(20261212);raw={};ref={}
    for day in DAYS:
        t=datetime.fromisoformat(day+'T07:00:00')
        for i in range(12*60):
            d=t+i*one;v=math.exp(rng.random()*.01)*100
            raw[d]=v;ref[transform(d,'zurich_minus_six')]=v*3.1
    r=summarize(raw,ref)
    assert r[DAYS[0]]['qualifying_offset'] is None
    assert [r[k]['qualifying_offset'] for k in DAYS[1:]]==[5,4,5]
    assert r[DAYS[2]]['offsets_to_utc']['new_york']==4
    return r
if __name__=='__main__':
    r=summarize(*load(*sys.argv[1:])) if len(sys.argv)>1 else fixture()
    print(json.dumps(r,sort_keys=True))
