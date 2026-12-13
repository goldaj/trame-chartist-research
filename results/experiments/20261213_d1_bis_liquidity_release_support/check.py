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
pubs=np.array([first(s) for s in ['2020-04-27','2020-07-30','2020-10-26','2021-01-28','2021-04-27','2021-07-28','2021-10-27']])
origin=t-DAY
correct=(f>prior)==y
w=np.where(y,.5/y.sum(),.5/(~y).sum())
assert round(100*np.sum(w*correct),3)==54.521
ages=(origin[:,None]-pubs[None,:])//DAY
out={}
for d in [1,7,30,'carried']:
    on=np.any((ages>=0) if d=='carried' else ((ages>=0)&(ages<d)),axis=1)
    out[d]={'origins':int(on.sum()),'errors':int((on&~correct).sum()),'oracle':float(np.sum(w*(correct|on)))}
print(json.dumps(out,indent=2))
