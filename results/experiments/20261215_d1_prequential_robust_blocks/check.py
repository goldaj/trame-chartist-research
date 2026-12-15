from pathlib import Path
from hashlib import sha256,sha1
import json,sys,numpy as np
D=86400
def ep(s):return int(np.datetime64(s,'s').astype('int64'))
def replay(t,h,base,side,group,r,eligible,activate,test,mode):
 out=base.copy();testidx=np.flatnonzero(test)
 for j in testidx:
  if not activate[j]:continue
  t0=t[testidx[0]]-h if mode=="frozen" else t[j]-h
  ii=np.flatnonzero(eligible&(t>t0-180*D)&(t<=t0))
  assert len(ii)>0 and ii[-1]<j and t[ii[-1]]<=t[j]-h
  def residual(idx):
   par=idx[side[idx]==side[j]]
   parent=r[par].sum()/(len(par)+8)
   a=idx[group[idx]==group[j]]
   return (r[a].sum()+8*parent)/(len(a)+8)
  if mode=="pooled":d=residual(ii)
  else:
   bins=(t0-t[ii])//(30*D)
   raw=[residual(ii[bins==b]) for b in range(6)]
   d=np.mean(raw) if mode=="mean" else np.median(raw)
  out[j]=np.clip(base[j]+.5*d,0,1)
 return out
def toy():
 t=np.arange(12)*D;y=np.arange(12)/15;p=np.repeat(.5,12);side=np.arange(12)%2;group=side*4+np.arange(12)%4
 active=np.ones(12,bool);test=t>=5*D
 r=y-p;a=replay(t,D,p,side,group,r,active,active,test,"pooled")
 z=r.copy();z[8]+=1;b=replay(t,D,p,side,group,z,active,active,test,"pooled")
 np.testing.assert_array_equal(a[:9],b[:9]);assert np.any(a[9:]!=b[9:])
 for mode in ("mean","median"):
  aa=replay(t,D,p,side,group,r,active,active,test,mode);bb=replay(t,D,p,side,group,z,active,active,test,mode)
  np.testing.assert_array_equal(aa[:9],bb[:9])
def main():
 toy()
 b=Path(sys.argv[1]).read_bytes()
 assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
 B={"__name__":"__frozen__"};exec(b,B)
 c,a=B["read"]("H1",Path("input"),3600);v=c<ep("2022-01-01");c=c[v];a=a[v]
 assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
 t,h,y,p,thr,test,ok,tr,F,amp,valid=B["load_all"]("D1",c,a)
 assert h==D and np.all(t%D==0)
 side=(p>thr).astype(int); f=F["trunk"]; j=np.maximum(0,np.searchsorted(t,t-7*D))
 avail=(t[j]==t-7*D)&ok[j]&ok
 assert np.all(t[j[avail]]<t[avail])
 initial=tr&avail
 elig=initial|(test&avail)
 split=float(np.median(f[initial,1]))
 group=4*side+2*(f[:,0]>0)+(f[:,1]>split)
 older=4*side+2*(f[:,0]>0)+(f[j,1]>split)
 pred={"twin":p}
 for k,raw,mode in [("pooled",group,"pooled"),("mean",group,"mean"),("median",group,"median")]:
  pred[k]=replay(t,h,p,side,raw,y-p,elig,avail,test,mode)
 out={}
 for year in (2020,2021):
  sel=(t>=ep(f"{year}-01-01"))&(t<ep(f"{year+1}-01-01")); yy=y[sel]; th=thr[sel];reference=p[sel]>th
  groups=t[sel].astype("datetime64[s]").astype("datetime64[M]")
  M=np.array([groups==k for k in np.unique(groups)],dtype=np.int64)
  i=np.random.default_rng(20261215).integers(len(M),size=(2000,len(M)));den=M.sum(1)[i].sum(1)
  sc={};loss={}
  for k,q in pred.items():
   pp=q[sel]; d=pp>th; good=d==yy;ch=d!=reference
   loss[k]=np.square(pp-yy)
   sc[k]=dict(ba_pct=50*float(good[yy].mean()+good[~yy].mean()),brier=float(loss[k].mean()),repairs=int((ch&good).sum()),harms=int((ch&~good).sum()))
  CI={k:np.quantile((M@(loss[k]-loss["median"]))[i].sum(1)/den,[.025,.975]).tolist() for k in ("pooled","mean","twin")}
  out[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),scores=sc,shape_brier_gain_ci=CI)
 print(json.dumps({"train_n":int(initial.sum()),"threshold_rng_training_only":split,"years":out},indent=2))
if __name__=="__main__":main()
