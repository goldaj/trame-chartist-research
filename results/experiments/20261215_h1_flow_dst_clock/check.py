import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='257035df6b8eea748875acc080a40f73d6c3616ef68474e0bb58955f7f02cb5c'
a=raw.decode()
a=a.replace('if min(o,cl,v,n)>0: book[t]=(np.log(cl/o),v,n)','ag=float(q[10]);assert 0<=ag<=v+1.e-6\n                    if min(o,cl,v,n)>0: book[t]=(np.log(cl/o),2*ag/v-1)')
assert 'ag=float(q[10])' in a
exec(compile(a.split('\ndef token(',1)[0],str(src),'exec'))

from datetime import datetime,timezone,timedelta
from zoneinfo import ZoneInfo
from functools import lru_cache
zones=[ZoneInfo(x) for x in ('UTC','America/New_York','Europe/Paris')]
@lru_cache(maxsize=400000)
def back(t,d,z):
    now=datetime.fromtimestamp(t,timezone.utc).astimezone(z)
    wall=now.replace(tzinfo=None)-timedelta(days=d)
    u=wall.replace(tzinfo=z,fold=0).astimezone(timezone.utc)
    if u.astimezone(z).replace(tzinfo=None)!=wall:return None
    r=int(u.timestamp());assert r<t and r%H==0
    return r
def stamp(s):return int(datetime.fromisoformat(s).timestamp())
u=stamp('2021-03-15T12:00:00+00:00')
assert back(u,7,zones[1])==stamp('2021-03-08T13:00:00+00:00') and back(u,7,zones[2])==u-7*24*H
u=stamp('2021-11-08T12:00:00+00:00')
assert back(u,7,zones[1])==stamp('2021-11-01T11:00:00+00:00') and back(u,7,zones[2])==u-7*24*H
def token(t,b):
    keys=list(range(t-6*H,t,H))
    assert len(keys)==6 and keys[-1]==t-H
    L=[[[back(x,k,z) for k in (7,14,21)] for x in keys] for z in zones]
    if any(v not in b for v in keys) or any(t0 not in b for g in L for xs in g for t0 in xs):return None
    r,f=np.array([b[t0] for t0 in keys]).T
    P=[r.sum(),np.abs(r).sum(),f.sum(),f[-1]]
    for R in L:
        a=np.array([[b[t0][1] for t0 in row] for row in R])
        m=np.median(a,axis=1)
        z=np.clip((f-m)/np.maximum(.05,np.median(abs(a-m[:,None]),axis=1)),-5,5)
        P.extend([np.sum(z>0)/6,sum(z),z[-1],float(z@np.sign(r))])
    return np.r_[P,L[1]!=L[0],L[2]!=L[0]]
z={k*H:(.002,float(k%8-4)/8) for k in range(1,535)}
np.testing.assert_equal(token(535*H,z),token(535*H,{**z,535*H:(2,1)}))
assert token(535*H,{k:v for k,v in z.items() if k!=534*H}) is None

FIT="\nZ=X[:,:8];sc=StandardScaler().fit(Z[tr]);model=LogisticRegression(C=.1,max_iter=500,tol=1e-10).fit(sc.transform(Z[tr]),y[tr])\nfor k,idx in [('UTC',range(4,8)),('NY',range(8,12)),('Paris',range(12,16))]:\n    V=X[:,[*range(4),*idx]]\n    q=base.copy();a0=model.predict_proba(sc.transform(V[ok]))[:,1]\n    q[ok]=expit(logit(np.clip(q[ok],1e-9,1-1e-9))+.25*(logit(np.clip(a0,1e-9,1-1e-9))-logit(y[tr].mean())))\n    arms[k]=q\nfor k,f in [('NY',16),('Paris',17)]:\n    z=X[:,f]==0\n    np.testing.assert_equal(arms[k][z],arms['UTC'][z])\n"
a=a[a.index('\nb,pins=read()'):]
a=a.replace('np.zeros(10)','np.zeros(18)').replace('np.unique((o[m]+3*24*H)//(7*24*H),return_inverse=True)','np.unique(o[m].astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)')
i=a.index('for k,i in');j=a.index("out={'n_train'")
a=a[:i]+FIT+a[j:]
a=a.replace('qualified=int(sum(m&ok)),scores=R','qualified=int(sum(m&ok)),changed_NY_inputs=int(sum(m&(X[:,16]>0))),changed_Paris_inputs=int(sum(m&(X[:,17]>0))),changed_NY_decision=int(sum(m&((arms["NY"]>p)!=(arms["UTC"]>p)))),changed_Paris_decision=int(sum(m&((arms["Paris"]>p)!=(arms["UTC"]>p)))),scores=R')
exec(compile(a,str(src),'exec'))
