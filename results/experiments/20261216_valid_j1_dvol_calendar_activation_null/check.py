from pathlib import Path
from itertools import combinations
from hashlib import sha1,sha256
import json,numpy as np,sys
loader,panel=sys.argv[1:]
b=Path(loader).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
B={"__name__":"__frozen__"};exec(b,B)
raw=Path(panel).read_bytes()
assert sha256(raw).hexdigest()=="69600ab14c8deb888123bc69bc646b7f1445b71ea23441699420baeade4e1204"
rows=np.array(json.loads(raw))
dt=(rows[:,0]/1000).astype("int64");dc=rows[:,4]
H=3600
ep=lambda d:int(np.datetime64(d,"s").astype("int64"))
start,end=ep("2021-04-01"),ep("2022-01-01")
assert np.all(dt%H==0) and np.all(np.diff(dt)>0) and np.all((dt>=start)&(dt+H<end))
assert np.isfinite(dc).all() and (dc>0).all()
c,a=B["read"]("H1",Path("input"),H); before=c<end;c=c[before];a=a[before]
assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
assert np.all(c%H==0)
orig=np.arange(start,end,H)
def series(extra):
    q=orig[:,None]-(2+extra+np.arange(48,-1,-1))[None,:]*H
    ix,ok=B["exact"](dt,q)
    z=np.log(dc[ix])
    qq=q+H
    bx,bok=B["exact"](c,qq)
    x=a[bx,3]
    assert np.all(q[:,-1]+H==orig-(1+extra)*H) and np.all(qq[:,-1]<orig)
    ready=ok.all(1)&bok.all(1)&np.isfinite(x).all(1)&(x>0).all(1)
    ret=np.diff(np.log(np.maximum(x,1e-100)),axis=1)
    now=np.sqrt(np.square(ret[:,24:]).sum(1));old=np.sqrt(np.square(ret[:,:24]).sum(1))
    return ready,z[:,-1],z[:,-1]-z[:,24],now,now-old
v,_,d,_,dr=series(23);w,_,D,_,_=series(47)
ready0=v&w
features={"intercept":np.empty((len(orig),0)),"spot":dr[:,None],"dvol":d[:,None],"fusion":np.c_[dr,d],"delayed":np.c_[dr,D]}

t,h,y,p,thr,test,ok,tr,F,amp,valid=B["load_all"]("D1",c,a)
o=t-h;assert h==24*H and (o%h==0).all()
j,exists=B["exact"](orig,o)
ready=ok&valid&exists&ready0[j]
fit=ready&(o>=start)&(t<ep("2021-07-01"))
hold=ok&valid&(o>=ep("2021-10-01"))&(t<end)
assert len(y[hold])==91 and t[fit].max()<o[hold].min()
g=features["fusion"][j];a0=g[fit];s0=a0.std(0);mu=a0.mean(0)
X=np.c_[np.ones(len(g)),(g-mu)/np.maximum(s0,1e-10)]
A=X[fit];I=np.eye(A.shape[1]);I[0,0]=0
mat=A.T@A+.5*fit.sum()*I
def pred(Y):
 beta=np.linalg.solve(mat,A.T@(Y[fit].astype(float)-p[fit]))
 beta[0]=0.
 return X[hold]@beta
u=y[hold]; dd=o[hold]; base=p[hold]>thr[hold]; good=base==u
delta=pred(y);np.testing.assert_equal(delta,pred(y^hold))
dv=np.where(ready[hold],np.clip(p[hold]+delta,0,1)>thr[hold],base)
rows=[["2021-10-27",-0.3378],["2021-11-01",1.5591],["2021-12-07",-1.1011],["2021-12-09",0.0842],["2021-12-15",-1.7519],["2021-12-16",0.1902],["2021-12-23",0.4807]]
days=np.array([ep(x[0])+2*h for x in rows]);directions=np.array([x[1]>0 for x in rows])
gi,gok=B["exact"](days,dd)
assert gok.sum()==7
macro=np.where(gok,directions[gi],base)
clock=np.where(gok,False,base)
w=np.where(u,50/u.sum(),50/(~u).sum())
score=lambda x:float(w@x)
def one(x):
 q=x==u
 return dict(ba=score(q),changed=int((x!=base).sum()),repair=int((~good&q).sum()),harm=int((good&~q).sum()))
result=dict(n=len(u),fit=int(fit.sum()),dvol_supported=int(ready[hold].sum()),macro_supported=int(gok.sum()),co_support=int((ready[hold]&gok).sum()),strategies={},oracle={})
for k,xx in dict(TWIN=base,DVOL=dv,GDPNow=macro,calendar=clock,priority=np.where(ready[hold],dv,macro),priority_calendar=np.where(ready[hold],dv,clock)).items():
 result["strategies"][k]=one(xx)
for k,x in dict(macro=macro,calendar=clock).items():
 D=(dv==u)&~good;M=(x==u)&~good
 result["oracle"][k]=dict(dvol=score(good|D),alone=score(good|M),union=score(good|D|M),shared=int((D&M).sum()),unique_macro=int((M&~D).sum()),unique_dvol=int((D&~M).sum()))

groups=(dd-dd[0])//(7*h)
ids=np.random.default_rng(20261216).integers(groups.max()+1,size=(4000,groups.max()+1))
f=lambda x:np.bincount(groups,weights=x)[ids].sum(1)
N1,N0=f(u),f(~u)
assert (N1>0).all() and (N0>0).all()
def interval(pred,ref):
 q=(pred==u).astype(int)-(ref==u).astype(int)
 gain=50*(f(q*u)/N1+f(q*~u)/N0)
 absolute=50*(f((pred==u)&u)/N1+f((pred==u)&~u)/N0)
 return dict(delta_two_sided_95=np.quantile(gain,[.025,.975]).tolist(),lower_one_sided_95_absolute=float(np.quantile(absolute,.05)))
result["descriptive_block_bootstrap"]={
 "DVOL_vs_TWIN":interval(dv,base),
 "priority_calendar_vs_DVOL":interval(np.where(ready[hold],dv,clock),dv),
 "priority_calendar_vs_TWIN":interval(np.where(ready[hold],dv,clock),base)}

e=(~ready[hold])&gok
unavailable=np.flatnonzero(~ready[hold]);true=np.flatnonzero(e)
assert (len(unavailable),len(true),(base&e).sum())==(19,2,1)
observed=score(np.where(e,False,dv)==u)
assert abs(observed-60.38647342995171)<1e-10
assert np.array_equal(dv[~ready[hold]],base[~ready[hold]])
weekday=(dd//h+3)%7
count={}
for typ in ["all","weekend","weekday"]:
 obs=sorted((weekday[true]>=5).tolist()) if typ=="weekend" else sorted(weekday[true].tolist())
 null=[];u0=0
 for a in combinations(unavailable,2):
  ids=list(a)
  if base[ids].sum()!=1:continue
  if typ=="weekend" and sorted((weekday[ids]>=5).tolist())!=obs:continue
  if typ=="weekday" and sorted(weekday[ids].tolist())!=obs:continue
  pred=dv.copy();pred[ids]=False
  null.append(score(pred==u))
  u0+=int(np.sum((pred!=dv)&(pred==u)))
 count[typ]=dict(n=len(null),better_or_equal=int((np.array(null)>=observed-1e-10).sum()),max=float(np.max(null)),min=float(np.min(null)),median=float(np.median(null)),repairs_over_all_masks=int(u0))
print(json.dumps(dict(n=len(u),n_unavailable=len(unavailable),observed=observed,null=count),indent=2,allow_nan=False))


