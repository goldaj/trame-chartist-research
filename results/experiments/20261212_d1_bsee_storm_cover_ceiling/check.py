from collections import Counter
from datetime import datetime, date, timedelta, timezone
from pathlib import Path
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, bars
from research.trame_parallel.valid_midnight_marker import check_midnight
DAY=86400
INDEX=(
 ('Nate','2017-10-05','2017-10-14'),('Harvey','2017-08-24','2017-09-04'),('Cindy','2017-06-21','2017-06-22'),
 ('Michael','2018-10-08','2018-10-16'),('Gordon','2018-09-04','2018-09-06'),
 ('Barry','2019-07-10','2019-07-20'),
 ('Zeta','2020-10-26','2020-11-04'),('Delta','2020-10-06','2020-10-16'),('Sally','2020-09-15','2020-09-22'),
 ('Laura','2020-08-22','2020-09-05'),('Marco','2020-08-22','2020-08-25'),('Cristobal','2020-06-05','2020-06-12'),
 ('Ida','2021-08-27','2021-09-17'),('Ida','2021-09-20','2021-09-23'),
)
def days(a,b):
    a,b=map(date.fromisoformat,(a,b))
    return {a+timedelta(days=k) for k in range((b-a).days+1)}
def active(origin,issue,ttl):
    i=np.searchsorted(issue,origin,side='right')-1
    return (i>=0)&(origin-issue[np.maximum(i,0)]<ttl)

if __name__=='__main__':
    check_midnight(1577836800)
    assert active(np.array([0,5,9,10,15]),np.array([5,10]),5).tolist()==[False,True,True,True,False]
    unique=sorted(set.union(*(days(a,b) for _,a,b in INDEX)))
    total=sum(len(days(a,b)) for _,a,b in INDEX)
    z=np.array([int(datetime(x.year,x.month,x.day,tzinfo=timezone.utc).timestamp()) for x in unique])
    d,pin=tr.daily_record(Path('.'),38)
    assert pin=='d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b'
    t,y,q,p=(d[k] for k in ('t','y','additive','prior'))
    assert len(t)==1826 and y.dtype==bool and np.all(t%DAY==0) and t.max()<1640995200
    tt,x=read('H1',Path('input'),3600)
    j=np.searchsorted(tt,1640995200)
    a,ohlc=bars(tt[:j],x[:j],DAY,3600)
    k=np.searchsorted(a,t)
    np.testing.assert_array_equal(a[k],t)
    np.testing.assert_array_equal(a[k-1],t-DAY)
    np.testing.assert_array_equal(ohlc[k,3]>ohlc[k-1,3],y)
    origin=t-DAY
    hit=(q>p)==y
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    out=dict(dates=len(unique),entries=total,storms=len({g for g,_,_ in INDEX}),base=float(w@hit),years=Counter(u.year for u in unique),runs={})
    for gate,offset in [('date_only',30),('indicative',18)]:
        issue=z+offset*3600
        for ttl in (24,48):
            cover=active(origin,issue,ttl*3600)
            out['runs'][f'{gate}_{ttl}']=dict(covered=int(cover.sum()),errors=int((cover&~hit).sum()),upper=float(w@(hit|cover)))
    print(json.dumps(out,sort_keys=True))
