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
 paired=Fm[:,2]!=Fm[:,3]
 codes={"displacement":pivot,"count":4*pivot+Fm[:,1],"clock":12*pivot+3*Fm[:,1]+Fm[:,2],"rotation":12*pivot+3*Fm[:,1]+Fm[:,3]}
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
   cmp="count" if k=="clock" else "twin"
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
def encode_steps(prior,r,pos_base):
 total=np.abs(prior).sum();cs=np.cumsum(np.abs(r));v=np.flatnonzero(cs>=total)
 d=int(np.sign(pos_base))
 if total<=0 or not len(v):return d,0,1,1
 k=int(v[0]);a=k//8+1
 def suffix(j):return int(np.sign(r[j+1:].sum()))+1 if j<23 else 1
 return d,a,suffix(k),suffix((k+8)%24)
def encode(bars):
 closes=np.log(bars[:,3]);starts=np.log(bars[:,0]);r=closes-starts
 return encode_steps(r[:24],r[24:],closes[-1]-starts[-24])
def hour_features(B,c,a,t,h):
 rows,ok=B["gather"](c,a,t-h)
 assert h==86400 and np.all(t%h==0)
 assert rows.shape[1]==48
 out=np.array([encode(r) if v else (0,0,1,1) for r,v in zip(rows,ok)])
 return out,ok
p=np.r_[4.,np.zeros(23)];q=np.r_[4.,3.,np.zeros(10),-1.,np.zeros(11)]
assert encode_steps(p,q,6)==(1,1,2,0)
assert encode_steps(p,q*.1,6)==(1,0,1,1)
exec(compile(s,"<pinned_D1_online_parent>","exec"),{"__name__":"__main__","hour_features":hour_features})
