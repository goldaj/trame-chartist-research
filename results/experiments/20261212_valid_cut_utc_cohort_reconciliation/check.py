from pathlib import Path
from hashlib import sha256
import numpy as np
import sys,csv,gzip
from datetime import datetime
DAY=86400
def stamp(y):return int(np.datetime64(str(y),'s').astype(int))
def go(p,source):
 assert sha256(p.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
 with np.load(p) as n:t=n['t']
 assert np.all(t%3600==0) and np.all(np.diff(t)>0)
 assert t.min()>=stamp(2017) and t.max()<stamp(2022)
 for y in range(2017,2022):
    a=t[(t>=stamp(y))&(t<stamp(y+1))]
    z=np.arange(stamp(y),stamp(y+1),3600)
    d=np.setdiff1d(z,a)
    print(y,len(z),len(a),len(d))
    if len(d):
        parts=np.split(d,np.flatnonzero(np.diff(d)!=3600)+1)
        for k in parts:print('gap',len(k),k[[0,-1]].astype('datetime64[s]').tolist())
 if source is not None:
    start=int(np.datetime64('2020-04-23','s').astype(int))
    end=int(np.datetime64('2020-04-29','s').astype(int));H=3600
    z=[[],[]]
    with gzip.open(source,'rt',encoding='utf-8',newline='') as f:
        rows=csv.reader(f)
        assert next(rows)[:6]==['datetime_utc','open','high','low','close','volume']
        for row in rows:
            date=row[0][:10]
            if date>='2020-04-29': break
            if date<'2020-04-23': continue
            assert row[0].endswith('+00:00')
            z[0].append(int(datetime.fromisoformat(row[0]).timestamp()));z[1].append(float(row[5])>0)
    tt,v=map(np.asarray,z)
    assert len(tt)>0 and (np.diff(tt)>0).all()
    print('source_missing_opens',np.setdiff1d(np.arange(start,end,H),tt).astype('datetime64[s]').tolist(),
          'nonpositive_volume_opens',tt[~v].astype('datetime64[s]').tolist())
    good=np.r_[False,(np.diff(tt)==H)&v[:-1]&v[1:]]
    i=np.arange(len(tt));since=i-np.maximum.accumulate(np.where(good,0,i))
    j=i[(since>=20)&(i<len(tt)-1)]
    j=j[tt[j+1]==tt[j]+H]
    target=tt[j]+2*H
    c=(t>=start+DAY)&(t<end-DAY)
    np.testing.assert_array_equal(t[c],target[(target>=start+DAY)&(target<end-DAY)])
    print('replay of DR8 guard matches CUT on four-day inner neighbourhood')
if __name__=='__main__':go(Path(sys.argv[1]),Path(sys.argv[2]) if len(sys.argv)>2 else None)
