from datetime import datetime,date,timedelta,timezone
from zoneinfo import ZoneInfo
from collections import Counter
import bisect
D=86400
H=3600
DAY=timedelta(days=1)
UTC=timezone.utc
NY=ZoneInfo('America/New_York')
START=date(2021,1,1);END=date(2022,1,1)
OFF={date.fromisoformat('2021-'+s) for s in ('01-01','01-18','02-15','04-02','05-31','07-05','09-06','11-25','12-24')}
HALF={date(2021,11,26)}
def stamp(d,h,zone):return int(datetime(d.year,d.month,d.day,h,tzinfo=zone).timestamp())
def run():
    closes=[];d=START-2*DAY
    clock=Counter()
    while d<END:
        if d.weekday()<5 and d not in OFF:
            z=stamp(d,13 if d in HALF else 16,NY)
            if d>=START:clock[(z%D)//H]+=1
            closes.append(z)
        d+=DAY
    assert len(closes)==254 and sum(clock.values())==252
    assert stamp(date(2021,11,26),13,NY)%D==18*H
    c=Counter();ages=[]
    for i in range(365):
        o=stamp(START+i*DAY,0,UTC)
        j=bisect.bisect_right(closes,o-H//2)-1
        assert j>=1 and closes[j]+H//2<=o
        lo,hi=closes[j-1:j+1]
        h=max(0,min(hi,o)-max(lo,o-D))
        c['disjoint' if h==0 else 'aligned' if h==D and hi-lo==D else 'partial']+=1
        if h:c[f'{h//H}h']+=1
        ages.append((o-hi)//H)
    print('UTC close hours',dict(clock),'overlap',dict(c),'max age',max(ages),'age >24h',sum(v>24 for v in ages))
    print('mismatches vs fixed 16,20,21 UTC',[252-clock[x] for x in (16,20,21)])
if __name__=='__main__':run()
