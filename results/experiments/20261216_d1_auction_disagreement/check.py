import json,sys
from hashlib import sha1,sha256
from pathlib import Path
import numpy as np
b=Path(sys.argv[1]).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
B={"__name__":"__frozen__"};exec(b,B)
c,a=B["read"]("H1",Path("input"),3600);keep=c<int(np.datetime64("2022-01-01","s").astype("int64"));c=c[keep];a=a[keep]
assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
t,h,y,p,thr,test,ok,tr,F,amp,valid=B["load_all"]("D1",c,a)
assert h==86400 and np.all(t%h==0)
from decimal import Decimal as D
def read(name,sha,n):
 p0=Path(sys.argv[2])/name
 raw=p0.read_bytes()
 assert sha256(raw).hexdigest()==sha
 d=sorted((r for r in json.loads(raw)["data"] if (r["original_security_term"],r["security_type"],r["inflation_index_security"],r["reopening"])==("7-Year","Note","No","No")),key=lambda x:x["auction_date"])
 assert len(d)==n==len({r["auction_date"][:7] for r in d})
 z=[]
 for r in d:
  firm,direct,indirect,comp,cover=map(D,(r[k] for k in ("primary_dealer_accepted","direct_bidder_accepted","indirect_bidder_accepted","comp_accepted","bid_to_cover_ratio")))
  assert firm+direct+indirect==comp>0
  z.append([r["auction_date"],firm/comp,cover])
 return z
u=read("7y2015_19.json","2bb1c48c14082ebda609b5f64191c22e85fdbfc1dd5ac323a40e9943504c8cef",60)
u+=read("7y2020_21.json","779a2653d2688ee482430176ba3001a32bf18a86c1a3a45b7029c9644f6307d9",24)
d0=np.array([np.datetime64(q[0],"s").astype("int64") for q in u])
assert np.all(np.diff(d0)>4*h)
z=np.array([2*int(u[k][2]>u[k-1][2])+int(u[k][1]<u[k-1][1]) if k>0 else -1 for k in range(len(u))])
origin=t-h
idx=np.searchsorted(d0+2*h,origin,side="right")-1
age=(origin-d0[np.maximum(idx,0)])//h
on=(idx>=2)&(age>=2)&(age<=4)
assert np.all(origin[on]>=d0[idx[on]]+2*h)
assert np.all((d0[idx[on]]+2*h)<int(np.datetime64("2022-01-01","s").astype("int64")))
phase=np.where(on,z[np.maximum(idx,1)]+1,0)
lag=np.where(on,z[np.maximum(idx-1,1)]+1,0)
side=(p>thr).astype(int);ready=ok&valid
features={"side":np.eye(2)[side],"calendar":np.eye(8)[4*side+np.where(on,age-1,0)],
          "content":np.eye(10)[5*side+phase],"delayed":np.eye(10)[5*side+lag]}
r=y.astype(float)-p
e0=int(np.datetime64("2021-01-01","s").astype("int64"))
alt=np.where(t>=e0,1-y,y).astype(float)-p
arms={"twin":p}
for k,X in features.items():
 for mode in (("frozen","expand") if k=="contiguous" else ("expand",)):
  q,_=B["stream"](t,h,r,p,X,tr&ready,test,ready,mode)
  mut,_=B["stream"](t,h,alt,p,X,tr&ready,test,ready,mode)
  np.testing.assert_equal(q[t<=e0],mut[t<=e0])
  arms[k+"_"+mode]=q
out={}
for yr in (2020,2021):
 sel=test&ready&(t.astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(str(yr),"Y"))
 yy=y[sel];ref=(p[sel]>thr[sel])==yy
 months=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([months==k for k in np.unique(months)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
 f=lambda x:(M@x)[I].sum(1)
 gg={}
 for k,u in arms.items():
  g=(u[sel]>thr[sel])==yy;delta=g.astype(int)-ref
  ci=50*(f(delta*yy)/f(yy)+f(delta*~yy)/f(~yy)); L=50*(f(g*yy)/f(yy)+f(g*~yy)/f(~yy))
  gg[k]=dict(ba=float(50*(g[yy].mean()+g[~yy].mean())),brier=float(((u[sel]-yy)**2).mean()),repair=int((delta==1).sum()),harm=int((delta==-1).sum()),delta_ci=np.quantile(ci,[.025,.975]).tolist(),lower_abs=float(np.quantile(L,.05)))
 out[yr]=dict(n=int(sel.sum()),scores=gg,release_origins=int((sel&on).sum()),release_events=int(len(np.unique(idx[sel&on]))),different_content=int((sel&(phase!=lag)).sum()))
print(json.dumps(out,indent=2))
