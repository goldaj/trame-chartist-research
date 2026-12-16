from pathlib import Path
from hashlib import sha1
import sys
p=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()=="df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b"
s=p.decode()
s=s.replace("Fm,av=minute_days(t,Path(\"input\"));avail=ok&av","Fm,av=hour_features(B,c,a,t,h);avail=ok&av")
start=s.index(" pivot=9*side")
s=s[:start]+''' pivot=3*side+Fm[:,0]+1
 both=Fm[:,4]!=12
 paired=Fm[:,2]!=Fm[:,3]
 codes={"displacement":pivot,"midday":9*pivot+Fm[:,1],"median_volume":9*pivot+Fm[:,2],"rotated_volume":9*pivot+Fm[:,3]}
 pred={"twin":p}
 for k,raw in codes.items():pred[k]=replay(t,h,p,side,raw,y-p,elig,avail,test,"online")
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
   cmp="twin"
   pq=pred[cmp][sel]; base=(pq>th)==yy
   diff=good.astype(int)-base.astype(int); loss=(pq-yy)**2-(pp-yy)**2
   dd=lambda z:z[i].sum(1)
   boots=50*(dd(M@(diff*yy))/dd(M@yy)+dd(M@(diff*~yy))/dd(M@~yy))
   sc[k]=dict(ba=50*float(good[yy].mean()+good[~yy].mean()),brier=float(np.square(pp-yy).mean()),repair=int(((v!=ref)&good).sum()),harm=int(((v!=ref)&~good).sum()),cmp=cmp,delta_ba_ci=np.quantile(boots,[.025,.975]).tolist(),gain_brier_ci=np.quantile(dd(M@loss)/den,[.025,.975]).tolist())
  out[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),cut_differs_from_noon=int((sel&avail&both).sum()),rotation_changes=int((sel&avail&paired).sum()),noon_changes=int((sel&avail&(Fm[:,1]!=Fm[:,2])).sum()),zero_volume=int((sel&avail&(Fm[:,5]>0)).sum()),cut_quartiles=np.quantile(Fm[sel&avail,4],[.25,.5,.75]).tolist(),scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def encode(o,c,v):
 assert (v>=0).all() and np.isfinite(v).all()
 med=lambda vv:int(np.clip(np.searchsorted(np.cumsum(vv),vv.sum()*.5)+1,1,23)) if vv.sum()>0 else 12
 def sides(k):return 3*(int(np.sign(c[k-1]-o[0]))+1)+int(np.sign(c[-1]-o[k]))+1
 a=med(v);b=med(np.roll(v,8))
 return int(np.sign(c[-1]-o[0])),sides(12),sides(a),sides(b),a,int(v.sum()==0)
def hour_features(B,c,a,t,h):
 rows,ok=B["gather"](c,a,t-h)
 assert h==86400 and np.all(t%h==0) and rows.shape[1]==48
 out=np.array([encode(r[-24:,0],r[-24:,3],r[-24:,4]) if v else (0,0,0,0,12,1) for r,v in zip(rows,ok)])
 return out,ok
p=np.r_[np.arange(12),np.arange(12,0,-1)]
v=np.arange(24)**8
assert encode(p,np.roll(p,-1),v)[4]!=encode(p,np.roll(p,-1),v[::-1])[4]
assert encode(p,np.roll(p,-1),np.zeros(24))[-2:]==(12,1)
exec(compile(s,"<pinned_D1_online_parent>","exec"),{"__name__":"__main__","hour_features":hour_features})
