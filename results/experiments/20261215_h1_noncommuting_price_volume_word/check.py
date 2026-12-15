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
  ii=np.flatnonzero(eligible&(t>t0-30*D)&(t<=t0))
  assert len(ii)>0 and ii[-1]<j and t[ii[-1]]<=t[j]-h
  p=ii[side[ii]==side[j]]
  parent=r[p].sum()/(len(p)+8)
  a=ii[group[ii]==group[j]]
  d=parent if mode=="side" else (r[a].sum()+8*parent)/(len(a)+8)
  out[j]=np.clip(base[j]+.5*d,0,1)
 return out
def toy():
 t=np.arange(12)*D;y=np.arange(12)/15;p=np.repeat(.5,12);side=np.arange(12)%2;group=side*4+np.arange(12)%4
 active=np.ones(12,bool);test=t>=5*D
 r=y-p;a=replay(t,D,p,side,group,r,active,active,test,"online")
 z=r.copy();z[8]+=1;b=replay(t,D,p,side,group,z,active,active,test,"online")
 np.testing.assert_array_equal(a[:9],b[:9]);assert np.any(a[9:]!=b[9:])
def first(xs):
 z=[]
 for a in xs:
  if a==0:continue
  if z and z[-1]==-a:z.pop()
  else:z.append(a)
 return z[0] if z else 0
def commute(xs):
 pp=int(np.sum(xs[np.abs(xs)==1]));vv=int(np.sum(xs[np.abs(xs)==2]))
 return int(np.sign(pp)) if pp else 2*int(np.sign(vv))
def fixture():
 seq=np.array([1,2,-1,-2]);assert first(seq)==1 and commute(seq)==0
 assert first([1,2,-2,-1])==0
def main():
 toy();fixture()
 b=Path(sys.argv[1]).read_bytes()
 assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
 B={"__name__":"__frozen__"};exec(b,B)
 c,a=B["read"]("H1",Path("input"),3600);v=c<ep("2022-01-01");c=c[v];a=a[v]
 assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
 t,h,y,p,thr,test,ok,tr,F,amp,valid=B["load_all"]("H1",c,a)
 assert h==3600 and np.all(t%h==0)
 side=(p>thr).astype(int); W=t[:,None]-h*np.arange(26,1,-1)
 assert np.all(W<t[:,None]-h)
 ix,aw=B["exact"](c,W); avail=aw.all(1)&ok
 P=np.sign(np.diff(a[ix,3],axis=1)).astype(int)
 V=2*np.sign(np.diff(a[ix,4],axis=1)).astype(int)
 seq=np.stack([P,V],axis=2)
 direct=np.zeros(len(t),int);inv=direct.copy();comm=direct.copy()
 for j in np.flatnonzero(avail):
  direct[j]=first(seq[j].ravel());inv[j]=first(seq[j,::-1].ravel())
  comm[j]=commute(seq[j].ravel())
 initial=tr&avail
 elig=initial|(test&avail)
 pred={"cut":p}
 for name,raw in [("stack",direct),("reverse",inv),("commute",comm)]:
  pred[name]=replay(t,h,p,side,5*side+raw+2,y-p,elig,avail,test,"online")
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
  CI={k:np.quantile((M@(loss[k]-loss["stack"]))[i].sum(1)/den,[.025,.975]).tolist() for k in ("reverse","commute","cut")}
  out[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),order_token_changes=int((sel&avail&(direct!=inv)).sum()),commute_token_changes=int((sel&avail&(direct!=comm)).sum()),scores=sc,stack_brier_gain_ci=CI)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
