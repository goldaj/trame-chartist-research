from pathlib import Path
from hashlib import sha1,sha256
import sys,json,numpy as np
H=3600
PINS=("10c6180e85ec6d893f128f902da9568d4825835b","86df540ba245643b2ee5f46bc055c57e7e7c3036")
def src(p,pin):
 r=Path(p).read_bytes()
 assert sha1(f"blob {len(r)}\0".encode()+r).hexdigest()==pin
 d={"__name__":"__frozen__"};exec(r,d);return d
def gather(t,x,points):
 j=np.searchsorted(t,points);j=np.minimum(j,len(t)-1)
 return x[j],(t[j]==points).all(1)
def area(x,y):
 X=np.cumsum(x,axis=1)-x;Y=np.cumsum(y,axis=1)-y
 return np.cumsum(X*y-Y*x,axis=1)
def encode(a,l):
 j=np.abs(a)>=l;idx=j.argmax(1);m=j.any(1)
 return np.c_[np.where(m,np.sign(a[np.arange(len(a)),idx]),0),np.where(m,(idx+1)/a.shape[1],0)]
def main():
 B=src(sys.argv[1],PINS[0]);F=src(sys.argv[2],PINS[1])
 s=F["s"]
 c,a=B["read"]("H1",Path("input"),H); v=c<s(2022);c=c[v];a=a[v]
 assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
 f=Path("exotic54/private_predictions.npz"); assert sha256(f.read_bytes()).hexdigest()==B["PINS"]["H1"]
 with np.load(f) as z:
  m=(z["t"]>=s(2020))&(z["t"]<s(2022))
  ts,y,q,th=[z[k][m] for k in ("t","y","cut","prior")]
 y=y.astype(bool);origin=ts-H
 e,ev,pins,rat=F["feed"](Path(sys.argv[3]));g=e<s(2022);e=e[g];ev=ev[g]
 steps=origin[:,None]-np.arange(12,0,-1)*H
 assert np.all(steps<origin[:,None])
 p,u=gather(c,a[:,3],np.c_[steps[:,0]-H,steps])
 x=np.sign(np.diff(p,axis=1)); flow=np.sign(2*ev[:,1]-ev[:,0])
 y0,v=gather(e,flow,steps);y1,w=gather(e,flow,steps-24*H)
 seen=u&v&w;tr=(ts<s(2021))&seen;te=ts>=s(2021)
 for i in np.flatnonzero(seen)[::137]:
  ee=np.searchsorted(e,origin[i],side="left");cc=np.searchsorted(c,origin[i],side="left")
  yy,ok=gather(e[:ee],flow[:ee],steps[i:i+1]);xx,ok1=gather(c[:cc],a[:cc,3],np.r_[steps[i,0]-H,steps[i]][None,:])
  assert ok[0] and ok1[0]
  np.testing.assert_array_equal(x[i:i+1],np.sign(np.diff(xx,axis=1)))
  np.testing.assert_array_equal(yy,y0[i:i+1])
 a0=area(x,y0);a1=area(x,y1)
 np.testing.assert_array_equal(area(y0[tr],x[tr]),-a0[tr])
 limit=max(1.,float(np.median(np.abs(a0[tr]).max(1))))
 enc=encode(a0,limit)
 variants={"sum":np.c_[x.sum(1),y0.sum(1)],"terminal":np.c_[np.sign(a0[:,-1]),np.abs(a0[:,-1])],"first":enc,"lagged":encode(a1,limit)}
 pred={"cut":q}
 for k,V in variants.items():
  A=V[tr]; sd=A.std(0);assert np.all(sd>0)
  X=np.c_[np.ones(len(V)),(V-A.mean(0))/sd]
  A=X[tr]; b=np.linalg.solve(A.T@A/len(A)+np.diag([0.,.25,.25]),A.T@(y[tr]-q[tr])/len(A))
  pred[k]=np.clip(q+np.where(seen,X@b,0),0,1)
 re={}
 for lo,hi in [("2021-01-01","2021-07-01"),("2021-07-01","2022-01-01")]:
  m=(ts>=s(lo))&(ts<s(hi)); yy=y[m];bb=q[m]>th[m]
  mo=ts[m].astype("datetime64[s]").astype("datetime64[M]")
  M=np.array([mo==i for i in np.unique(mo)],dtype=np.int64)
  jj=np.random.default_rng(20261215).integers(len(M),size=(2000,len(M)))
  den1=(M@yy)[jj].sum(1);den0=(M@~yy)[jj].sum(1)
  sc={}; Hh={}
  for k,v0 in pred.items():
   v=v0[m];zz=v>th[m];ok=zz==yy;delta=zz!=bb;Hh[k]=ok.astype(int)
   sc[k]=dict(ba_pct=float(50*(ok[yy].mean()+ok[~yy].mean())),brier=float(np.square(v-yy).mean()),repairs=int((delta&ok).sum()),harms=int((delta&~ok).sum()))
  CI={}
  for k in ("cut","terminal","lagged"):
   dd=Hh["first"]-Hh[k];g=50*((M@(dd*yy))[jj].sum(1)/den1+(M@(dd*~yy))[jj].sum(1)/den0)
   CI[k]=np.quantile(g,[.025,.975]).tolist()
  re[lo]=dict(n=int(m.sum()),support=int((seen&m).sum()),first_passes=int((seen&m&(enc[:,0]!=0)).sum()),terminal_zero_and_early_hit=int((seen&m&(enc[:,0]!=0)&(a0[:,-1]==0)).sum()),scores=sc,delta_ba_ci=CI)
 print(json.dumps({"train_n":int(tr.sum()),"threshold_double_area":limit,"sources":pins,"irregular":rat,"years":re},indent=2))
if __name__=="__main__":main()
