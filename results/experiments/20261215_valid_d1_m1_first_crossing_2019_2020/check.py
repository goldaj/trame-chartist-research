from pathlib import Path
import tempfile,hashlib,sys,json,itertools
import numpy as np
from research.token_grammar.triscope import fit
d,h=map(Path,sys.argv[1:3])
r=h.read_bytes()
old=hashlib.sha256(r).hexdigest()
assert old=="b2dda10c974c4c82719d33b924f2c4e14866d1645efcdf0acd888b7d76786323"
s=d.read_bytes()
assert hashlib.sha256(s).hexdigest()=="a136c796cf18123eabca94bb47b85d925512a57236e840151d7b5adfba3ce02a"
s=s.decode()
patch=r.decode().replace('PINS={2020:', 'PINS={2019:"0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c",2020:')
assert patch.count("0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c")==1
with tempfile.TemporaryDirectory() as tmp:
    f=Path(tmp)/"source.py";f.write_text(patch)
    got=hashlib.sha256(f.read_bytes()).hexdigest()
    s=s[:s.index('cut=int(np.datetime64("2021"')].replace(old,got)
    a=sys.argv[:];g={}
    try:
        sys.argv=[a[0],str(f)];exec(compile(s,str(d),"exec"),g)
    finally:sys.argv=a
t,o,y,p,q,ok,X=[g[k] for k in ("t","o","y","p","q","ok","X")]
DAY=86400
features={"common":X[:,:4],"first":X[:,:8],"extrema":np.c_[X[:,:4],X[:,8:12]],
   "half_swap":np.c_[X[:,:4],X[:,12:16]]}
def date(x):return int(np.datetime64(str(x),"s").astype(int))
R={}
for label,lo,yr in [("2019_to_2020",2019,2020),("2020_to_2021",2020,2021),("2019_20_to_2021",2019,2021)]:
    tr=ok&(o>=date(lo)+DAY)&(t<date(yr)-20*DAY)
    ev=(o>=date(yr))&(t<date(yr+1))
    e=ev&ok
    assert sum(tr)>=90 and e.any()
    yy=y[ev];B=(q[ev]>p[ev])==yy
    W={}
    for k,Y in [("TWIN",None),*features.items()]:
        z=q.copy()
        if Y is not None:z[e]=fit(Y,q,y,tr,e)
        w=z[ev];h=(w>p[ev])==yy;v=h.astype(int)-B.astype(int)
        a=v!=0;t0=o[ev].astype("datetime64[s]")
        weeks=(o[ev]//DAY+3)//7
        months=t0.astype("datetime64[M]")
        npos=int(sum(yy));nneg=int(sum(~yy));z0=np.where(yy,v*nneg,v*npos)
        b=np.array([z0[months==m].sum() for m in np.unique(months[a])],dtype=int)
        rand=np.array(list(itertools.product([-1,1],repeat=len(b))),dtype=int)
        pv=float(np.mean(abs(rand@b)>=abs(sum(b))))
        C=h|B
        W[k]=dict(ba=float((h[yy].mean()+h[~yy].mean())/2),brier=float(np.square(w-yy).mean()),
          repairs=int(sum(h&~B)),harms=int(sum(~h&B)),active_iso_weeks=len(np.unique(weeks[a])),
          active_months=len(b),monthly_sign_p=pv,two_arm_oracle=float((C[yy].mean()+C[~yy].mean())/2))
    R[label]=dict(n=int(sum(ev)),eligible=int(sum(e)),train=int(sum(tr)),scores=W)
# Replay original 2021 test at identical cutoff; 2019 influences only the other split.
assert (R["2020_to_2021"]["scores"]["first"]["repairs"],R["2020_to_2021"]["scores"]["first"]["harms"])==(6,4)
print(json.dumps(R,indent=2))
