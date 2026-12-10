"""Separate quarter observation from publication for a Z.1 macro block."""
import json,sys
from hashlib import sha256
from pathlib import Path
from datetime import datetime,date,time,timedelta
from zoneinfo import ZoneInfo
import numpy as np
NY=ZoneInfo("America/New_York")
ROWS=[["2015-09-18","2015 Q2",364.4,354.3],["2015-12-10","2015 Q3",289.4,364.4],["2016-03-10","2015 Q4",289.4,289.4],["2016-06-09","2016 Q1",265.7,289.4],["2016-09-16","2016 Q2",275.7,265.7],["2016-12-08","2016 Q3",298.9,275.7],["2017-03-09","2016 Q4",277,298.9],["2017-06-08","2017 Q1",279.9,277],["2017-09-21","2017 Q2",295.2,279.9],["2017-12-07","2017 Q3",290.9,295.2],["2018-03-08","2017 Q4",307.7,290.9],["2018-06-07","2018 Q1",311.9,307.7],["2018-09-20","2018 Q2",334.8,338.2],["2018-12-06","2018 Q3",335.9,333],["2019-03-07","2018 Q4",302.3,335.9],["2019-06-06","2019 Q1",292.4,302.3],["2019-09-20","2019 Q2",310.7,292.4],["2019-12-12","2019 Q3",309,310.6],["2020-03-12","2019 Q4",325.7,309],["2020-06-11","2020 Q1",337.7,325.6],["2020-09-21","2020 Q2",319.4,337.7],["2020-12-10","2020 Q3",385,319.5],["2021-03-11","2020 Q4",482.4,385],["2021-06-10","2021 Q1",573.7,482.4],["2021-09-23","2021 Q2",595.2,573.7],["2021-12-09","2021 Q3",571.4,595.2]]
def clock():
    out=[]
    for d,q,x,y in ROWS:
        issue=date.fromisoformat(d); yr=int(q[:4]);quarter=int(q[-1])
        next_y=yr+(quarter==4);next_m=(3*quarter)%12+1
        naive=datetime(next_y,next_m,1,tzinfo=NY)
        strict=datetime.combine(issue+timedelta(days=1),time(0),NY)
        out.append((int(naive.timestamp()),int(strict.timestamp()),int(np.sign(x-y))))
    e=np.array(out)
    assert e.shape==(26,3) and np.all(np.diff(e[:,:2],axis=0)>0) and np.all(e[:,0]<e[:,1])
    return e
def run():
    e=clock();out={}
    for hz,stem,sha,n,lag in (
      ("H1","rationalgrid_h1_1045","a96124aef5af113c78019e8c7087b6f16a4514130527f665e077a71264f46cc5",43800,3*3600),
      ("D1","rationalgrid_d1_945","10cdb0c251f29e63e88be68316319ba3ec66b001c8b3b7bafffee9693521485e",1826,2*86400)):
        p=Path("experiments-local",stem,"a","private_predictions.npz");assert sha256(p.read_bytes()).hexdigest()==sha
        with np.load(p,allow_pickle=False) as t:x=t["t"]-lag
        assert len(x)==n and (np.diff(x)>0).all() and x.max()<int(datetime(2022,1,1,tzinfo=NY).timestamp())
        a=np.searchsorted(e[:,0],x,side="right")-1;b=np.searchsorted(e[:,1],x,side="right")-1
        assert np.all(a>=b) and np.all(b>=0)
        out[hz]=dict(n=n,different_edition=int((a!=b).sum()),different_qoq_sign=int((e[a,2]!=e[b,2]).sum()),
                     usable_distinct_editions=int(len(np.unique(b))),actual_updates=int((np.diff(b)>0).sum()),
                     older_120_days=int((x-e[b,1]>120*86400).sum()))
    return dict(train_editions=int((e[:,1]<int(datetime(2017,1,1,tzinfo=NY).timestamp())).sum()),
                delay_days_min=float(np.min(e[:,1]-e[:,0])/86400),delay_days_max=float(np.max(e[:,1]-e[:,0])/86400),horizons=out)
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
