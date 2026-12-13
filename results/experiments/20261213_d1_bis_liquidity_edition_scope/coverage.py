import hashlib, json, sys
from pathlib import Path
import numpy as np

from datetime import datetime,time,timedelta
from zoneinfo import ZoneInfo
p=Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
with np.load(p) as z:
    t,y,f,prior=[z[k].reshape(-1) for k in ('t','y','additive','prior')]
assert len(t)==1826 and t[0]==1483228800 and t[-1]<1640995200 and set(y)=={0,1}
DAY=86400
assert np.all(np.diff(t)==DAY)
def first(s):
    d=datetime.strptime(s,'%Y-%m-%d').date()
    a=int(datetime.combine(d+timedelta(days=1),time.min,ZoneInfo('Europe/Zurich')).timestamp())
    return ((a+DAY-1)//DAY)*DAY
assert first('2020-04-27')==int(np.datetime64('2020-04-28','s').astype(int))
assert first('2021-01-28')==int(np.datetime64('2021-01-29','s').astype(int))
original=[('2019-01-31',3),('2019-04-30',2),('2019-07-31',4),('2020-04-27',6),('2020-07-30',7),('2020-10-26',6),('2021-01-28',5),('2021-04-27',5),('2021-07-28',4),('2021-10-27',5)]
citation='2019-11-02'
seq=original[:3]+[(citation,4),(None,None)]+original[3:]
origin=t-DAY
y=y.astype(bool)
correct=(f>prior)==y
w=np.where(y,.5/y.sum(),.5/(~y).sum())
assert round(100*np.sum(w*correct),3)==54.521
chg=[first(d) for (a,x),(d,z) in zip(seq,seq[1:]) if x is not None and z is not None and x!=z]
groups={'seven':[first(d) for d,_ in original[3:]],'original':[first(d) for d,_ in original],'with_citation':[first(d) for d,_ in original]+[int(datetime.fromisoformat(citation+'T00:00:00+00:00').timestamp())],'change_original':chg,'change_with_citation':chg}
out={}
for name,dates in groups.items():
    ages=(origin[:,None]-np.array(dates)[None,:])//DAY
    out[name]={}
    for d in [1,7,30]:
        on=np.any((ages>=0)&(ages<d),axis=1)
        out[name][d]={'origins':int(on.sum()),'errors':int((on&~correct).sum()),'oracle_pct':round(100*float(np.sum(w*(correct|on))),6)}
assert out['seven'][30]['origins']==210 and out['seven'][30]['errors']==91
print(json.dumps(out,indent=2))
