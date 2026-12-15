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
  if len(ii)<5:continue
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
def rhythm(path,r):
 hit=[];start=None;sign=0
 for i,x in enumerate(path):
  if start is None:
   if abs(x)>=r:start=i;sign=1 if x>0 else -1
  elif abs(x)<=r/2:
   hit.append((sign,i-start));start=None
   if len(hit)==2:
    a,b=hit
    return (int(a[0]==b[0]),int(np.sign(b[1]-a[1]))+1)
 return None
def fixture():
 assert rhythm([0,2,2,0,-2,0],1)==(0,0)
 assert rhythm([0,2,0,-2],1) is None
def main():
 toy();fixture()
 b=Path(sys.argv[1]).read_bytes()
 assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
 B={"__name__":"__frozen__"};exec(b,B)
 c,a=B["read"]("H1",Path("input"),3600);v=c<ep("2022-01-01");c=c[v];a=a[v]
 assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
 t,h,y,p,thr,test,ok,tr,F,amp,valid=B["load_all"]("D1",c,a)
 assert h==D and np.all(t%D==0)
 side=(p>thr).astype(int); A,av=B["gather"](c,a,t-D); assert np.array_equal(ok,av)
 A=A.copy();A[~ok]=1
 widths=.25*np.log(A[:,:24,1].max(1)/A[:,:24,2].min(1))
 path=np.log(A[:,24:,3]/A[:,24,0,None])
 rev=np.cumsum(np.diff(np.c_[np.zeros(len(t)),path],axis=1)[:,::-1],axis=1)
 np.testing.assert_allclose(path[:,-1],rev[:,-1],atol=1e-14)
 f=np.full((len(t),2),-1);g=f.copy()
 for ix in np.flatnonzero(ok&(widths>0)):
  rr=rhythm(path[ix],widths[ix]);ss=rhythm(rev[ix],widths[ix])
  if rr is not None:f[ix]=rr
  if ss is not None:g[ix]=ss
 avail=(f[:,0]>=0)&(g[:,0]>=0)
 initial=tr&avail
 elig=initial|(test&avail)
 pivot=6*side+3*f[:,0];group=pivot+f[:,1];older=6*side+3*g[:,0]+g[:,1]
 pred={"twin":p}
 for name,raw in [("sign",pivot),("rhythm",group),("reverse",older)]:
  pred[name]=replay(t,h,p,side,raw,y-p,elig,avail,test,"online")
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
  CI={k:np.quantile((M@(loss[k]-loss["rhythm"]))[i].sum(1)/den,[.025,.975]).tolist() for k in ("sign","reverse","twin")}
  out[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),scores=sc,rhythm_brier_gain_ci=CI)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
