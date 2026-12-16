from pathlib import Path
from hashlib import sha1
import sys
p=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()=="df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b"
s=p.decode()
s=s.replace("Fm,av=minute_days(t,Path(\"input\"));avail=ok&av","Fm,av=hour_features(B,c,a,t,h);avail=ok&av")
start=s.index(" pivot=9*side")
s=s[:start]+''' pivot=3*side+Fm[:,0]+1
 state=3*pivot+Fm[:,1]
 both=Fm[:,1]>0
 paired=Fm[:,2]!=Fm[:,3]
 codes={"displacement":pivot,"count":state,"sequence":25*state+Fm[:,2],"unordered":25*state+Fm[:,3]}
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
  out[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),returned=int((sel&avail&both).sum()),two_returns=int((sel&avail&(Fm[:,1]==2)).sum()),sequence_vs_bag=int((sel&avail&paired).sum()),open_fragment=int((sel&avail&(Fm[:,4]>0)).sum()),vocabulary={k:int(len(np.unique(raw[sel&avail]))) for k,raw in codes.items()},scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def parse(x):
 anchor=x[0]; start=0; direction=0; out=[]
 for k,z in enumerate(x[1:],1):
  delta=z-anchor
  if direction==0:
   if abs(delta)>=.001:direction=int(np.sign(delta));start=k
  elif direction*delta<=0:
   letter=1+2*(direction>0)+int(k-start>3)
   out.append((k,letter))
   anchor=z; direction=0
 return out,len(x)-start if direction else 0
def encode(r):
 x=np.log(np.r_[r[0,0],r[:,3]])
 out,age=parse(x); le=([0,0]+[v for k,v in out])[-2:]
 return int(np.sign(x[-1]-x[0])),min(2,len(out)),5*le[0]+le[1],5*min(le)+max(le),age
def hour_features(B,c,a,t,h):
 rows,ok=B["gather"](c,a,t-h)
 assert h==86400 and np.all(t%h==0) and rows.shape[1]==48
 out=np.array([encode(r[-24:]) if v else (0,0,0,0,0) for r,v in zip(rows,ok)])
 return out,ok
z=np.array([0,.002,-.001,-.003,.001,.005,.006])
assert parse(z)[0]==[(2,3),(4,1)] and parse(z)[1]==2
for i in range(1,len(z)+1):
 assert parse(z[:i])[0]==[(k,v) for k,v in parse(z)[0] if k<i]
exec(compile(s,"<pinned_D1_online_parent>","exec"),{"__name__":"__main__","hour_features":hour_features})
