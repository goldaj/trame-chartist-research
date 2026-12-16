from pathlib import Path
from hashlib import sha1
import sys
p=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()=="df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b"
s=p.decode()
s=s.replace("Fm,av=minute_days(t,Path(\"input\"));avail=ok&av","Fm,av=hour_features(B,c,a,t,h);avail=ok&av")
start=s.index(" pivot=9*side")
s=s[:start]+''' pivot=3*side+Fm[:,0]+1
 state=9*pivot+3*(Fm[:,1]+1)+Fm[:,2]+1
 both=Fm[:,3]!=0
 paired=Fm[:,3]!=Fm[:,4]
 codes={"displacement":pivot,"marginales":state,"couplage":3*state+Fm[:,3]+1,"rotation":3*state+Fm[:,4]+1}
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
  out[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),nonzero=int((sel&avail&both).sum()),rotation_changes=int((sel&avail&paired).sum()),vocabulary={k:int(len(np.unique(raw[sel&avail]))) for k,raw in codes.items()},scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def patterns(c,w):
 v=lambda x:int(np.sign(x.sum()))
 return v(c),v(w),v(c*w),v(c*np.roll(w,7))
def encode(r):
 o,h,l,c=r[:,:4].T
 wick=np.sign(np.round(((h-np.maximum(o,c))-(np.minimum(o,c)-l))/o,12))
 body=np.sign(c-o)
 return int(np.sign(c[-1]-o[0])),*patterns(body[:-1],wick[1:])
def hour_features(B,c,a,t,h):
 rows,ok=B["gather"](c,a,t-h)
 assert h==86400 and np.all(t%h==0) and rows.shape[1]==48
 out=np.array([encode(r[-24:]) if v else (0,0,0,0,0) for r,v in zip(rows,ok)])
 return out,ok
z=np.array([-1]*11+[1]*11+[0])
assert patterns(z,z)==(0,0,1,-1) and sorted(z)==sorted(-z) and patterns(z,-z)[2]==-1
exec(compile(s,"<pinned_D1_online_parent>","exec"),{"__name__":"__main__","hour_features":hour_features})
