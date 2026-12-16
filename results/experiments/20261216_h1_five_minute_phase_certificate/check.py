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
def minute_hours(t,root):
 import gzip,csv
 from datetime import datetime
 pins={2019:"0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c",2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
 out={}
 for year,pin in pins.items():
  path=root/f"BTCUSD_bitstamp_1min_{year}.csv.gz"
  assert sha256(path.read_bytes()).hexdigest()==pin
  since=-1; prev=-1; a=[]
  def add():
   if len(a)!=60 or prev!=since+3600-60:return
   x=np.array([a[0][0]]+[p[1] for p in a])
   out[since+3600]=x
  with gzip.open(path,"rt",newline="") as g:
   rr=csv.reader(g);assert next(rr)[:6]==["datetime_utc","open","high","low","close","volume"]
   for row in rr:
    assert row[0][:4]==str(year) and row[0].endswith("+00:00")
    ti=int(datetime.fromisoformat(row[0]).timestamp());assert ti%60==0 and ti>prev
    st=(ti//3600)*3600
    if st!=since:add();since=st;a=[]
    a.append((float(row[1]),float(row[4])));prev=ti
   add()
 lag=t-7200
 x=np.array([out.get(int(k),np.zeros(61)) for k in lag])
 ok=np.array([int(k) in out for k in lag]);assert (lag<t-3600).all()
 def votes(x,start):
  d=np.rint(x[:,start:start+31]*1e8).astype(np.int64)
  inc=np.diff(d,axis=1)
  rolled=[np.roll(inc,q,axis=1).reshape(len(x),6,5).sum(2) for q in range(5)]
  assert all(np.array_equal(z.sum(1),inc.sum(1)) for z in rolled)
  flags=np.array([np.sign(np.sign(z).sum(1)) for z in rolled])
  z=np.sign(np.sign(np.diff(x[:,start:start+31:5],axis=1)).sum(1))
  assert np.array_equal(flags[0],z)
  c=np.where(np.all(flags==flags[0],axis=0),flags[0],2)
  return c,flags[0],np.sign(d[:,-1]-d[:,0])
 c,d=votes(x,0),votes(x,30)
 return np.column_stack([k for pair in zip(c,d) for k in pair]),ok
def main():
 toy()
 b=Path(sys.argv[1]).read_bytes()
 assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
 B={"__name__":"__frozen__"};exec(b,B)
 c,a=B["read"]("H1",Path("input"),3600);v=c<ep("2022-01-01");c=c[v];a=a[v]
 assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
 t,h,y,p,thr,test,ok,tr,F,amp,valid=B["load_all"]("H1",c,a)
 assert h==3600 and np.all(t%h==0)
 side=(p>thr).astype(int); f,av=minute_hours(t,Path("input"));avail=ok&av
 initial=tr&avail
 elig=initial|(test&avail)
 n=lambda col:16*side+4*(f[:,col]+1)+(f[:,col+1]+1)
 codes=[n(c) for c in (0,2,4)]
 pred={"cut":p}
 for name,raw in zip(("stable","m5","displacement"),codes):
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
  CI={k:np.quantile((M@(loss[k]-loss["stable"]))[i].sum(1)/den,[.025,.975]).tolist() for k in ("m5","displacement","cut")}
  out[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),certified_both=int((sel&avail&(f[:,0]!=2)&(f[:,1]!=2)).sum()),scores=sc,stable_brier_gain_ci=CI)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
