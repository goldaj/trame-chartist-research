from pathlib import Path
from hashlib import sha1
import json,sys,numpy as np
x,v,p,b=sys.argv[1:]
def run(file,sha):
 frozen=Path(file).read_bytes()
 assert sha1(f"blob {len(frozen)}\0".encode()+frozen).hexdigest()==sha
 s=frozen.decode().replace(' out={}',' capture(t,y,thr,test,avail,pred)\n  return\n out={}',1)
 # Put only the capture/return inside the parent main(), suppress its summary.
 s=s.replace('  return\n out={}',' return\n out={}',1)
 s=s.replace('"hour_features":hour_features}', '"hour_features":hour_features,"capture":capture}')
 got=[]
 def capture(t,y,th,test,av,pred):
  got.append((t,y,th,test,av,pred))
 sys.argv=[file,p,b]
 exec(compile(s,file,"exec"),{"__name__":"__main__","capture":capture})
 assert len(got)==1
 return got[0]
xx=run(x,"06b2f03655e1294c359f96c3c0720851aa746cfa")
t,y,th,test,av,P=xx
def vix():
 from csv import DictReader
 from hashlib import sha256
 F={"VIXCLS":"12c41074c6ddbac7c8ded2b7894947821765933abf9acd035a7ef8cfc25ecd57","VXVCLS":"66dfb34f4d37ac9ae782431e52b108751935e81ccdc2318e57f2bfa7723336e4"}
 def read(k):
  path=Path(v)/"experiments-local/world_vix_curve"/(k+".csv")
  assert sha256(path.read_bytes()).hexdigest()==F[k]
  with path.open() as f:
   return {r["observation_date"]:float(r[k]) for r in DictReader(f) if r[k] not in ("",".")}
 a=read("VIXCLS");b=read("VXVCLS");ks=sorted(a.keys()&b.keys())
 assert all("2012-01-01"<=d<="2021-12-31" for d in ks)
 ts=np.array(ks,dtype="datetime64[D]").astype("int64")
 curve=np.array([a[d]>b[d] for d in ks])
 orig=t//86400-1
 at=np.searchsorted(ts,orig-2,side="right")-1
 q=np.maximum(at,0)
 assert np.all(ts[q[at>=0]]<=orig[at>=0]-2)
 fresh=(at>=5)&(orig-ts[q]<=5)
 base=P["twin"]; exp=P["pressure"]; delta=(exp>th)!=(base>th)
 use=fresh&curve[q];late=fresh&curve[np.maximum(0,q-5)]
 return fresh,use,late
def cot():
 from research.s3r_exotic.cotmargin_h1_272 import source,arms,check_arms
 check_arms()
 dates,releases,net,pins=source(Path(v))
 orig=t-86400
 features,fresh,i=arms(orig,np.ones(len(orig)),dates,releases,net)
 q=np.maximum(i,2)
 assert (releases[0][q[fresh]]<=orig[fresh]).all()
 base=P["twin"]; exp=P["pressure"]; delta=(exp>th)!=(base>th)
 use=fresh&(net[q]>net[q-1]);late=fresh&(net[q-1]>net[q-2])
 return fresh,use,late
def peg():
 from research.s3r_exotic.pegstress_h1_238 import source
 from research.s3r_exotic.perpdistance_h1_230 import exact
 tape=source(Path(v))
 orig=t-86400
 keys=orig[:,None]-np.arange(1,49)*3600
 assert (keys<orig[:,None]).all()
 z=exact(tape,keys)
 fresh=np.isfinite(z).all(1)
 def cross(u):return (u.max(1)>=1.0005)&(u.min(1)<=.9995)
 a=z[:,:24];old=z[:,24:]
 use=fresh&cross(a);late=fresh&cross(old)
 spread=fresh&(np.round(np.ptp(a,axis=1),10)>=.001)
 assert not (use&~spread).any()
 base=P["twin"]; exp=P["pressure"]
 return fresh,use,late
def rates():
 from research.s3r_d1.treasury import source
 pins=["526ee267e36f080d5519445b711a09683dcd01df2f71775424280d126cff0561","59444366e710574c87cce249192d24dcb688915df77533757d0786e6f3cc9736","879fb2f5bb2f0cee08971ba17fd2e98f304342c64622ce2ecad267a40ad430ef"]
 rows={}
 h=86400
 for yr,sha in zip((2019,2020,2021),pins):
  meta,val=source(Path(v)/"treasury_sources",yr)
  assert meta["sha256"]==sha
  rows.update(val)
 dates=np.array(sorted(rows));vals=np.array([rows[d] for d in dates])
 orig=t-h
 idx=np.searchsorted(dates+3*h,orig,side="right")-1
 q=np.maximum(idx,2)
 w=vals[q[:,None]-np.arange(3)]
 fresh=(idx>=2)&(orig-dates[q]<=8*h)&(dates[q]<int(np.datetime64("2021-12-06","s").astype("int64")))&np.isfinite(w).all((1,2))
 assert np.all(dates[q[fresh]]+3*h<=orig[fresh])
 level=np.diff(w[:,:,2],axis=1)*-1
 slope=-np.diff(w[:,:,2]-w[:,:,0],axis=1)
 assert np.all(np.diff(dates)>0)
 def rank(j):return (np.round(level[:,j],8)>0)&(np.round(slope[:,j],8)>0)
 use=fresh&rank(0);late=fresh&rank(1)
 spread=fresh&(np.round(level[:,0],8)>0)
 base=P["twin"]; exp=P["pressure"]
 return fresh,use,late
base=P["twin"]; exp=P["pressure"]
D={k:f() for k,f in {"vix":vix,"cot":cot,"peg":peg,"rates":rates}.items()}
fresh=np.logical_and.reduce([d[0] for d in D.values()])
uses={k:fresh&d[1] for k,d in D.items()}
count=np.stack(list(uses.values())).sum(0)
old_count=np.stack([fresh&d[2] for d in D.values()]).sum(0)
use=fresh&(count>=2);late=fresh&(old_count>=2)
assert (count[~fresh]==0).all() and (old_count[~fresh]==0).all()
W=86400
def route(labels,state,lag):
 h=t-W-lag*W
 lo=np.searchsorted(t,h-180*W,side="right")
 hi=np.searchsorted(t,h,side="right")
 assert (hi<=np.arange(len(t))).all()
 best=np.zeros(len(t)); w=np.zeros(len(t))
 for group in np.unique(state):
  j=fresh&test&av&(state==group)
  C=np.r_[0,np.cumsum(j)]; n=C[hi]-C[lo]
  for a in (.25,.5,.75,1.):
   q=base+a*(exp-base)
   e=np.where(j,(base-labels)**2-(q-labels)**2,0)
   S=np.r_[0.,np.cumsum(e)]
   gain=S[hi]-S[lo]-.1*a*a
   select=j&(n>=12)&(gain>best+1e-12)
   best[select]=gain[select];w[select]=a
 return w
S=np.minimum(count,2); Z=np.zeros(len(t),int)
live=route(y,S,0); lag=route(y,S,7); noext=route(y,Z,0)
ix=np.flatnonzero(test)[len(np.flatnonzero(test))//2]
future=y.copy();future[ix:]=~future[ix:]
for state,d,g in ((S,0,live),(S,7,lag),(Z,0,noext)):
 span=np.searchsorted(t,t[ix]+(d+1)*W,side="left")
 np.testing.assert_array_equal(route(future,state,d)[:span],g[:span])
d0=base>th;d1=exp>th
def brier_oracle(a,b,q,y,enabled):
 u=np.where(enabled&((b-y)**2<(a-y)**2),b,a)
 attainable=((a>q)==y)|(enabled&((b>q)==y))
 assert np.array_equal((u>q)==y,attainable)
 return u
from itertools import product
for a,b,q,f,en in product(np.linspace(0,1,6),np.linspace(0,1,6),np.linspace(0,1,6),(False,True),(False,True)):
 brier_oracle(a,b,q,f,en)
oracle=brier_oracle(base,exp,th,y,fresh)
out={}
for year in (2020,2021):
 sel=test&av&(t>=int(np.datetime64(f"{year}-01-01","s").astype("int64")))&(t<int(np.datetime64(f"{year+1}-01-01","s").astype("int64")))
 Y=y[sel];h=th[sel];p0=base[sel];ref=p0>h
 same=(d0==d1)[sel]; sup=fresh[sel]
 models={"twin":base,"quarter":base+.25*fresh*(exp-base),"online":base+live*(exp-base),"delayed":base+lag*(exp-base),
         "no_external":base+noext*(exp-base),"oracle":oracle}
 scores={}
 for k,q in models.items():
  pp=q[sel]
  gain=(p0-Y)**2-(pp-Y)**2
  d=pp>h; correct=d==Y
  assert np.all(np.abs(gain[~sup])<1e-14)
  scores[k]=dict(ba=float(50*(correct[Y].mean()+correct[~Y].mean())), brier=float(np.square(pp-Y).mean()),
    agrees_gain_sum=float(gain[same].sum()), disagrees_gain_sum=float(gain[~same].sum()), repair=int(((d!=ref)&correct).sum()), harm=int(((d!=ref)&~correct).sum()))
 out[year]=dict(n=int(sel.sum()),support=int(sup.sum()),same_direction_support=int((same&sup).sum()),
  disagree_support=int((~same&sup).sum()),scores=scores)
print(json.dumps(out,indent=2))
