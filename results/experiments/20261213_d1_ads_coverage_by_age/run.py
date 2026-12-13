import json
from hashlib import sha256
from pathlib import Path
import numpy as np
H=3600; END=1640995200

p=Path('daily39/private_predictions.npz')
assert sha256(p.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(p) as z:t,y,p,q=[z[k] for k in ('t','y','prior','additive')]
D=86400
assert len(t)==1826 and (np.diff(t)==D).all() and (t%D==0).all() and t.max()<END
days=np.asarray(["2020-03-17","2020-03-19","2020-03-26","2020-03-27","2020-04-02","2020-04-03","2020-04-09","2020-04-15","2020-04-16","2020-04-23","2020-04-29","2020-04-30","2020-05-07","2020-05-08","2020-05-14","2020-05-15","2020-05-21","2020-05-28","2020-05-29","2020-06-04","2020-06-05","2020-06-11","2020-06-16","2020-06-18","2020-06-25","2020-06-26","2020-07-02"],dtype='datetime64[D]').astype('int64')*D
assert len(days)==27 and (np.diff(days)>0).all()
origin=t-D; allow=days+D; target=y.astype(bool); v=q>p; err=v!=target
def ba(e):
    return float(1-(e[target].mean()+e[~target].mean())/2)
out={}
last=0.
for n in (1,3,7,14):
    ok=((origin[:,None]>=allow)&(origin[:,None]<allow+n*D)).any(axis=1)
    assert not ok[origin<allow[0]].any()
    cap=ba(err&~ok); assert cap>=last
    last=cap
    out[n]={"origins":int(ok.sum()),"miss":[int((ok&err&(target==k)).sum()) for k in (0,1)],"ceiling":cap}
print(json.dumps({"N":len(y),"baseline":ba(err),"bounds":out}))

