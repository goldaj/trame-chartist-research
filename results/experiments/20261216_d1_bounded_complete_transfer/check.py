from pathlib import Path
from hashlib import sha1
import sys
p=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()=="df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b"
s=p.decode()
s=s.replace("Fm,av=minute_days(t,Path(\"input\"));avail=ok&av","Fm,av=hour_features(B,c,a,t,h);avail=ok&av")
start=s.index(" pivot=9*side")
s=s[:start]+''' pivot=3*side+Fm[:,0]+1
 both=Fm[:,1]>0
 paired=Fm[:,1]!=Fm[:,2]
 codes={"displacement":pivot,"causal":4*pivot+Fm[:,1],"fixed":4*pivot+Fm[:,2],"rotation":4*pivot+Fm[:,3]}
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
   cmp="fixed" if k=="causal" else "twin"
   pq=pred[cmp][sel]; base=(pq>th)==yy
   diff=good.astype(int)-base.astype(int); loss=(pq-yy)**2-(pp-yy)**2
   dd=lambda z:z[i].sum(1)
   boots=50*(dd(M@(diff*yy))/dd(M@yy)+dd(M@(diff*~yy))/dd(M@~yy))
   sc[k]=dict(ba=50*float(good[yy].mean()+good[~yy].mean()),brier=float(np.square(pp-yy).mean()),repair=int(((v!=ref)&good).sum()),harm=int(((v!=ref)&~good).sum()),cmp=cmp,delta_ba_ci=np.quantile(boots,[.025,.975]).tolist(),gain_brier_ci=np.quantile(dd(M@loss)/den,[.025,.975]).tolist())
  out[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),returned=int((sel&avail&both).sum()),phase_changed=int((sel&avail&paired).sum()),scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def count(s):
 latest=[-1]*3;last=-1; emits=0
 for i,z in enumerate(s):
  latest[z]=i
  if min(latest)>last and i-min(latest)<4:
   last=i;emits+=1
 return emits
def fixed(s):
 return sum(len(set(s[i:i+4]))==3 for i in range(0,len(s)-3,4))
def encode(bars):
 r=np.log(bars[:,3])-np.log(bars[:,0]);tau=np.median(np.abs(r[:24]))
 s=np.where(r[24:]>tau,2,np.where(r[24:]< -tau,0,1))
 d=int(np.sign(np.log(bars[-1,3])-np.log(bars[-24,0])))
 return (d,min(3,count(s)),min(3,fixed(s)),min(3,count(np.roll(s,8))))
def hour_features(B,c,a,t,h):
 rows,ok=B["gather"](c,a,t-h)
 assert h==86400 and np.all(t%h==0)
 assert B["gather"](c,a,t[:1]-h)[0].shape[1]==48
 out=np.array([encode(r) if v else (0,0,0,0) for r,v in zip(rows,ok)])
 return out,ok
z=[0,0,0,1,2,2,2,2];assert count(z)==1 and fixed(z)==0
exec(compile(s,"<pinned_D1_online_parent>","exec"),{"__name__":"__main__","hour_features":hour_features})
