from pathlib import Path
from hashlib import sha1
import json,sys,numpy as np
p,b=sys.argv[1:]
parent=Path(p).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b"
s=parent.decode()
s=s.replace('Fm,av=minute_days(t,Path("input"))','Fm,av=hour_features(B,c,a,t,h)')
assert 'Fm,av=hour_features(B,c,a,t,h)' in s
s=s[:s.index(" pivot=9*side")]+''' pivot=9*side
 codes={"weight":pivot+Fm[:,0],"unit":pivot+Fm[:,1],"interleave":pivot+Fm[:,2],"rotated":pivot+Fm[:,3]}
 pred={"twin":p}
 for k,raw in codes.items():
  pred[k]=replay(t,h,p,side,raw,y-p,elig,avail,test,"online")
 out={}
 for year in (2020,2021):
  sel=(t>=ep(f"{year}-01-01"))&(t<ep(f"{year+1}-01-01"))
  yy=y[sel]; th=thr[sel]; ref=p[sel]>th
  groups=t[sel].astype("datetime64[s]").astype("datetime64[M]")
  M=np.array([groups==k for k in np.unique(groups)],int)
  I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)));dd=lambda z:z[I].sum(1)
  sc={}
  for k,q in pred.items():
   pp=q[sel]; d=pp>th; good=d==yy
   ci={}
   for comp in ("twin","unit","interleave","rotated"):
    pb=pred[comp][sel]; base=(pb>th)==yy
    diff=good.astype(int)-base.astype(int); loss=(pb-yy)**2-(pp-yy)**2
    bs=50*(dd(M@(diff*yy))/dd(M@yy)+dd(M@(diff*~yy))/dd(M@~yy))
    ci[comp]=dict(ba=np.quantile(bs,[.025,.975]).tolist(),brier=np.quantile(dd(M@loss)/dd(M.sum(1)),[.025,.975]).tolist())
   sc[k]=dict(ba=50.*float(good[yy].mean()+good[~yy].mean()),brier=float(((pp-yy)**2).mean()),repair=int(((d!=ref)&good).sum()),harm=int(((d!=ref)&~good).sum()),ci=ci)
  out[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),token_changes=[int((sel&avail&(Fm[:,0]!=Fm[:,i])).sum()) for i in [1,2,3]],scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
def signs(z,w,ids):
 n=w[ids].sum()
 r=(w[ids]@z[ids])/n if n>0 else 0
 return int(r>.05)-int(r<-.05)
def encode(a):
 hi,lo,c,v=a[:,1:5].T
 width=hi-lo
 z=np.divide((c-lo)-(hi-c),width,out=np.zeros_like(c,dtype=float),where=width>0)
 # Input OHLC generated from exact past prices; enforce physical close interval.
 assert (np.abs(z)<=1.00001).all() and (v>=0).all()
 ix=np.arange(24)
 z0=[ix[:12],ix[12:]];z1=[ix[::2],ix[1::2]]
 codes=[]
 for w,pair in [(v,z0),(np.ones(24),z0),(v,z1),(np.roll(v,6),z0)]:
  l,r=(signs(z,w,u) for u in pair)
  codes.append(3*(l+1)+r+1)
 return codes
def hour_features(B,c,a,t,h):
 rows,ok=B["gather"](c,a,t-h)
 assert h==86400 and np.all(t%h==0) and rows.shape[1]==48
 out=np.array([encode(r[-24:]) if good else (0,0,0,0) for r,good in zip(rows,ok)])
 return out,ok
z=np.c_[np.ones(24)*100,np.ones(24)*101,np.ones(24)*99,np.repeat([100.8,99.2],12),np.ones(24)*5]
assert encode(z)==[6,6,4,6]
z1=z.copy();z1[:,:4]*=10;z1[:,4]*=3
assert encode(z1)==encode(z)
sys.argv=[p,b]
exec(compile(s,"<pinned_D1_online_parent>","exec"),{"__name__":"__main__","hour_features":hour_features})
