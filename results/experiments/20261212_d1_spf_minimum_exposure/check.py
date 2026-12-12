import json
from hashlib import sha256
from pathlib import Path
from datetime import datetime,date,time,timedelta
from zoneinfo import ZoneInfo
import numpy as np
D=86400
data=Path("daily39/private_predictions.npz").read_bytes()
assert sha256(data).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
r=np.load("daily39/private_predictions.npz",allow_pickle=False)
t,y,p,q=[r[k] for k in ("t","y","prior","additive")]
assert len(t)==1826 and list(np.bincount(y.astype(int)))==[843,983] and t.max()<1640995200 and np.all(t%D==0)
o=t-D
releases="2017-02-10 2017-05-12 2017-08-11 2017-11-13 2018-02-09 2018-05-11 2018-08-10 2018-11-13 2019-03-22 2019-05-10 2019-08-09 2019-11-15 2020-02-14 2020-05-15 2020-08-14 2020-11-16 2021-02-12 2021-05-14 2021-08-13 2021-11-15"
E=np.array([int(datetime.combine(date.fromisoformat(d)+timedelta(days=1),time(),ZoneInfo('America/New_York')).timestamp()) for d in releases.split()])
day=((E+D-1)//D)*D
assert np.all((day>=E)&(day-E<D))
pred=q>p
def calculate(scope,pulse):
    gate=scope&np.isin(o,np.concatenate([day+i*D for i in range(pulse)]))
    fail=gate&(pred!=y)
    cnt=np.bincount(y[scope].astype(int));fix=np.bincount(y[fail].astype(int),minlength=2)
    base=np.bincount(y[scope&(pred==y)].astype(int),minlength=2)/cnt
    return dict(n=int(scope.sum()),eligible=int(gate.sum()),fix=fix.tolist(),base=float(base.mean()),oracle=float((base+fix/cnt).mean()))
result={}
for tag,m in [('full',np.ones(len(t),bool)),('2020_21',t>=1577836800)]:
    score={n:calculate(m,n) for n in range(1,31)}
    for n in range(2,31): assert score[n]["oracle"]>=score[n-1]["oracle"]
    limit=next((k for k,v in score.items() if v["oracle"]>=.60),None)
    result[tag]=dict(points={k:score[k] for k in (1,3,7,14,21,30)},
                     first=limit,first_data=score.get(limit))
print(json.dumps(result))
