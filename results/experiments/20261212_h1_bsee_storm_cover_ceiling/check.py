import json
from datetime import datetime,timezone
from pathlib import Path
import numpy as np
from bsee_dates import INDEX,days,active
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
END=1640995200

if __name__=='__main__':
    assert active(np.array([0,5,9,10,15]),np.array([5,10]),5).tolist()==[False,True,True,True,False]
    dates=sorted(set.union(*(days(a,b) for _,a,b in INDEX)))
    assert len(dates)==125
    z=np.array([int(datetime(x.year,x.month,x.day,tzinfo=timezone.utc).timestamp()) for x in dates])
    dt,pin=tr.hourly(Path('.'),54)
    assert pin=='b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381'
    t,y,q,p=(dt[k] for k in ('t','y','cut','prior'))
    assert len(t)==43800 and y.dtype==bool and np.all(t%3600==0) and t.max()<END
    tt,x=read('H1',Path('input'),3600)
    k=np.searchsorted(tt,t)
    np.testing.assert_array_equal(tt[k],t)
    np.testing.assert_array_equal(tt[k-1],t-3600)
    np.testing.assert_array_equal(x[k,3]>x[k-1,3],y)
    origin=t-3600
    hit=(q>p)==y
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    out=dict(dates=len(dates),n=len(y),base=float(w@hit),runs={})
    for ttl in (24,48):
        date=active(origin,z+30*3600,ttl*3600)
        indicative=active(origin,z+18*3600,ttl*3600)
        for name,cover in [('date_only',date),('indicative',indicative),
                           ('intersection',date&indicative),('union',date|indicative)]:
            out['runs'][f'{name}_{ttl}']=dict(covered=int(cover.sum()),errors=int((cover&~hit).sum()),upper=float(w@(hit|cover)))
    print(json.dumps(out,sort_keys=True))
