from pathlib import Path
from hashlib import sha256,sha1
import json,sys,numpy as np
D=86400
def ep(s):return int(np.datetime64(s,'s').astype('int64'))
def replay(t,h,base,X,r,w,eligible,activate,test,frozen=False):
 out=base.copy();testidx=np.flatnonzero(test)
 for j in testidx:
  if not activate[j]:continue
  t0=t[testidx[0]]-h if frozen else t[j]-h
  ii=np.flatnonzero(eligible&(t>t0-180*D)&(t<=t0))
  assert len(ii)>0 and ii[-1]<j and t[ii[-1]]<=t[j]-h
  z=X[ii];v=w[ii];A=z.T@(z*v[:,None]);B=z.T@(r[ii]*v)
  decay=np.eye(z.shape[1])*.1*v.sum()
  out[j]=np.clip(base[j]+.5*(X[j]@np.linalg.solve(A+decay,B)),0,1)
 return out
def toy():
 t=np.arange(12)*D;y=np.arange(12)/15;p=np.repeat(.5,12);X=np.c_[np.ones(12),np.arange(12)/12]
 active=np.ones(12,bool);test=t>=5*D;w=np.ones(12)
 r=y-p;a=replay(t,D,p,X,r,w,active,active,test)
 z=r.copy();z[8]+=1;v=w.copy();v[8]=2
 b=replay(t,D,p,X,z,v,active,active,test)
 np.testing.assert_array_equal(a[:9],b[:9]);assert np.any(a[9:]!=b[9:])
def main():
 toy()
 b=Path(sys.argv[1]).read_bytes()
 assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
 B={"__name__":"__frozen__"};exec(b,B)
 c,a=B["read"]("H1",Path("input"),3600);v=c<ep("2022-01-01");c=c[v];a=a[v]
 assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
 t,h,y,p,thr,test,ok,tr,F,amp,valid=B["load_all"]("D1",c,a)
 assert h==D and np.all(t%D==0)
 v=ok&valid
 initial=tr&v
 elig=initial|(test&v)
 f=F["intervals"]; mean=f[initial].mean(0);sd=f[initial].std(0);assert np.all(sd>0)
 X=np.c_[np.ones(len(f)),(f-mean)/sd]
 big=np.abs(np.expm1(np.where(y,amp,-amp)))>.01
 ww={"equal":np.ones(len(t)),"large":1+big,"small":1+~big,"frozen_large":1+big}
 pred={"twin":p}
 for k,w in ww.items():
  pred[k]=replay(t,h,p,X,y-p,w,elig,v,test,k=="frozen_large")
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
  CI={k:np.quantile((M@(loss[k]-loss["large"]))[i].sum(1)/den,[.025,.975]).tolist() for k in ("equal","small","frozen_large","twin")}
  out[year]=dict(n=int(sel.sum()),active=int((sel&v).sum()),past_label_amplitude_counts_for_description=int((sel&v&big).sum()),scores=sc,large_brier_gain_ci=CI)
 print(json.dumps({"train_n":int(initial.sum()),"months":out},indent=2))
if __name__=="__main__":main()
