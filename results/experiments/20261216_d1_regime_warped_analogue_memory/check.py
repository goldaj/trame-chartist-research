from pathlib import Path
from hashlib import sha1
import sys
p=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()=="df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b"
s=p.decode()
s=s.replace("Fm,av=minute_days(t,Path(\"input\"));avail=ok&av","Fm,av=hour_features(B,c,a,t,h);avail=ok&av")
start=s.index(" pivot=9*side")
s=s[:start]+''' def route(f,side,t,h,p,r,elig,activate,test,mode):
  seq=np.flatnonzero(test); ids=np.flatnonzero(elig); ti=t[ids]; out=p.copy()
  for j in seq:
   if not activate[j]:continue
   cut=(t[seq[0]] if mode=="frozen" else t[j])-h
   end=np.searchsorted(ti,cut,side="right")
   use=ids[max(0,end-180):end][::-1]
   use=use[side[use]==side[j]]
   if mode in ("warp","frozen"):
    use=use[np.argsort(warp(f[use],f[j]),kind="stable")]
   if mode=="fixed_slots":
    use=use[np.argsort((f[use]!=f[j]).sum(1),kind="stable")]
   use=use[:16]
   if len(use):
    assert use.max()<j and t[use].max()<=t[j]-h
    out[j]=np.clip(p[j]+.5*r[use].sum()/(len(use)+8),0,1)
  return out
 ix=np.arange(18); ff=np.ones((18,6),int); tmp=np.full(18,.5); yy=np.zeros(18); side0=np.zeros(18)
 active=np.ones(18,bool); test0=ix>=8
 z0=route(ff,side0,ix,1,tmp,yy,active,active,test0,"warp");yy[12]=1
 z1=route(ff,side0,ix,1,tmp,yy,active,active,test0,"warp")
 np.testing.assert_equal(z0[:13],z1[:13]);assert (z0[13:]!=z1[13:]).any()
 pred={"twin":p}
 for k in ("warp","frozen","fixed_slots","recent"):pred[k]=route(Fm,side,t,h,p,y-p,elig,avail,test,k)
 out={}
 for year in (2020,2021):
  sel=(t>=ep(f"{year}-01-01"))&(t<ep(f"{year+1}-01-01")); yy=y[sel]; th=thr[sel]
  ref=p[sel]>th; good0=ref==yy
  groups=t[sel].astype("datetime64[s]").astype("datetime64[M]")
  M=np.array([groups==k for k in np.unique(groups)],dtype=np.int64)
  i=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M))); den=M.sum(1)[i].sum(1)
  sc={}
  for k,q in pred.items():
   pp=q[sel]; v=pp>th; good=v==yy
   cmp="fixed_slots" if k=="warp" else "twin"
   pq=pred[cmp][sel]; base=(pq>th)==yy
   diff=good.astype(int)-base.astype(int); loss=(pq-yy)**2-(pp-yy)**2
   dd=lambda z:z[i].sum(1)
   boots=50*(dd(M@(diff*yy))/dd(M@yy)+dd(M@(diff*~yy))/dd(M@~yy))
   sc[k]=dict(ba=50*float(good[yy].mean()+good[~yy].mean()),brier=float(np.square(pp-yy).mean()),repair=int(((v!=ref)&good).sum()),harm=int(((v!=ref)&~good).sum()),cmp=cmp,delta_ba_ci=np.quantile(boots,[.025,.975]).tolist(),gain_brier_ci=np.quantile(dd(M@loss)/den,[.025,.975]).tolist())
  out[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def encode(close):
 return np.sign(np.diff(np.r_[1.,close[3::4]])).astype(int)
def warp(a,b):
 z=np.full((7,7,len(a)),99,dtype=np.int16);z[0,0]=0
 for i in range(1,7):
  for j in range(max(1,i-1),min(6,i+1)+1):
   z[i,j]=(a[:,i-1]!=b[j-1])+np.minimum(np.minimum(z[i-1,j],z[i,j-1]),z[i-1,j-1])
 return z[6,6]
def hour_features(B,c,a,t,h):
 rows,ok=B["gather"](c,a,t-h)
 assert h==86400 and np.all(t%h==0)
 out=np.array([encode(r[-24:,3]/r[-24,0]) if v else (0,)*6 for r,v in zip(rows,ok)])
 return out,ok
aa=np.array([[-1,-1,1,1,0,0]])
bb=np.array([-1,1,1,0,0,0])
assert (aa[0]!=bb).sum()==2 and warp(aa,bb)[0]==0
exec(compile(s,"<pinned_D1_online_parent>","exec"),{"__name__":"__main__","hour_features":hour_features,"warp":warp})