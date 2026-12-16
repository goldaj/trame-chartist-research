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
  if not len(ii):continue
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
def minute_days(t,root):
 import gzip,csv
 from datetime import datetime
 pins={2018:"5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822",2019:"0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c",2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
 out={};masks={}
 for year,pin in pins.items():
  path=root/f"BTCUSD_bitstamp_1min_{year}.csv.gz"
  assert sha256(path.read_bytes()).hexdigest()==pin
  since=-1; prev=-1; a=[]
  def add():
   if len(a)!=1440 or prev!=since+D-60:return
   x=np.array([a[0][0]]+[p[1] for p in a])
   s=np.sign(np.diff(x)); v=np.array([p[2] for p in a])
   assert np.isfinite(v).all() and (v>=0).all()
   idx=np.argsort(-v,kind="stable")[:144]; rev=(idx+720)%1440
   assert len(set(idx))==len(set(rev))==144
   masks[since]=idx
   if since-7*D in masks and since-28*D in masks:
    out[since+D]=(int(np.sign(x[-1]-x[0])),int(np.sign(s[idx].sum())),
                  int(np.sign(s[masks[since-7*D]].sum())),int(np.sign(s[masks[since-28*D]].sum())))
  with gzip.open(path,"rt",newline="") as g:
   rr=csv.reader(g);assert next(rr)[:6]==["datetime_utc","open","high","low","close","volume"]
   for row in rr:
    assert row[0][:4]==str(year) and row[0].endswith("+00:00")
    ti=int(datetime.fromisoformat(row[0]).timestamp());assert ti%60==0 and ti>prev
    st=(ti//D)*D
    if st!=since:add();since=st;a=[]
    a.append((float(row[1]),float(row[4]),float(row[5])));prev=ti
   add()
 lag=t-D
 feat=np.array([out.get(int(k),(0,0,0,0)) for k in lag])
 ok=np.array([int(k) in out for k in lag]);assert (lag<t).all()
 return feat,ok
def main():
 toy()
 b=Path(sys.argv[1]).read_bytes()
 assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
 B={"__name__":"__frozen__"};exec(b,B)
 c,a=B["read"]("H1",Path("input"),3600);v=c<ep("2022-01-01");c=c[v];a=a[v]
 assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
 t,h,y,p,thr,test,ok,tr,F,amp,valid=B["load_all"]("D1",c,a)
 assert h==D and np.all(t%D==0)
 side=(p>thr).astype(int); Fm,av=minute_days(t,Path("input"));avail=ok&av
 initial=tr&avail
 elig=initial|(test&avail)
 pivot=9*side+3*(Fm[:,0]+1)
 label=lambda c:np.where((Fm[:,0]==0)|(c==0),0,np.where(Fm[:,0]==c,1,2))
 native=pivot+label(Fm[:,1]);coarse=pivot+label(Fm[:,2]);witness=pivot+label(Fm[:,3])
 pred={"twin":p}
 for name,raw in [("past7",coarse),("top",native),("past28",witness)]:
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
  CI={k:np.quantile((M@(loss[k]-loss["top"]))[i].sum(1)/den,[.025,.975]).tolist() for k in ("past7","past28","twin")}
  before=(pred["past7"][sel]>th)!=reference
  later=(pred["past28"][sel]>th)!=reference
  mask=sel&avail; univ=avail[sel]&~(before|later)
  act=univ&((pred["top"][sel]>th)!=reference)
  wrong=reference!=yy
  w=np.where(yy,50/yy.sum(),50/(~yy).sum())*wrong
  gsum=float(w[act].sum())
  strata=groups.astype(int)*2+reference
  null=np.zeros(2048);rng=np.random.default_rng(20261216)
  for z in np.unique(strata[act]):
   q=np.flatnonzero(univ&(strata==z));b=int((act&(strata==z)).sum())
   null+=np.fromiter((w[rng.choice(q,b,replace=False)].sum() for _ in range(len(null))),float,len(null))
  out[year]=dict(n=int(sel.sum()),active=int(mask.sum()),scores=sc,top_brier_gain_ci=CI,
    unique=int(act.sum()),repairs_unique=int((act&wrong).sum()),oracle_add=gsum,
    placebo_p95=float(np.quantile(null,.95)),placebo_upper=float((null>=gsum-1e-12).mean()))
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
