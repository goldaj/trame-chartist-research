from pathlib import Path
from hashlib import sha256
from datetime import datetime
import json,sys
import numpy as np
D=86400
def stamp(s):return int(datetime.fromisoformat(s.replace("Z","+00:00")).timestamp())
source=Path(sys.argv[1]).read_bytes()
assert sha256(source).hexdigest()=="ca8d23a381ee30309d33a273b56f14db5c921cf98cb41b77467a0ac7a9521687"
data=json.loads(source)
rows=[]
for month,v in data['months'].items():
    e=data['editions'][v['release']]
    when=stamp(e['scheduled_utc']);start=stamp(e['safe_D1'])
    assert when<start and start%D==0 and start==(when//D+1)*D
    orig=np.sign(v['spread'])
    last=np.sign(v['revisions'][-1]['spread']) if v['revisions'] else orig
    rows.append((start,orig!=last))
assert len(rows)==10 and np.all(np.diff([q[0] for q in rows])>2*7*D)
p=Path(sys.argv[2]);assert sha256(p.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
with np.load(p) as j:t,y,u=(j['t'],j['y'],j['additive']>j['prior'])
o=t-D
assert len(o)==1826 and np.all(np.diff(o)>0) and np.all(o%D==0) and max(t)<1640995200
m=(o>=1609459200)&(o<1640995200)
o=o[m];y=y[m];u=u[m]
w=np.where(y,.5/sum(y),.5/sum(~y));good=u==y
base=float(w@good)
r=dict(n=len(y),twin=base,n_editions=len(rows),flip_months=int(sum(z for k,z in rows)),windows={})
for width in (1,3,7):
    results={}
    for delay in (0,7):
        a=[]
        for start,bad in rows:
            a.extend((ot,bad) for ot in range(start+delay*D,start+(delay+width)*D,D))
        d=dict(a);assert len(d)==len(a)
        act=np.isin(o,list(d))
        assert np.all(o[act]>=1609459200)
        flips=np.array([d.get(x,False) for x in o])
        mass=float(w@(act&~good))
        results[delay]=dict(active=int(act.sum()),errors=int((act&~good).sum()),
                            oracle=base+mass,half_repair=base+.5*mass,
                            retrospectively_relabeled_days=int(flips.sum()),
                            error_mass_in_relabeled_days=float(w@(flips&~good)))
    r['windows'][width]=results
print(json.dumps(r,indent=2))
