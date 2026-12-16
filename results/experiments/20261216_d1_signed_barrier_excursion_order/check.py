from pathlib import Path
from hashlib import sha1
import sys
p=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()=="df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b"
s=p.decode(); start=s.index("   s=int(np.sign"); end=s.index("  with gzip",start)
s=s[:start]+'''   assert x[0]>0
   u=np.flatnonzero(x[1:]>=1.005*x[0]); d=np.flatnonzero(x[1:]<=.995*x[0])
   mask=int(bool(len(u)))+2*int(bool(len(d)))
   order=(1 if u[0]<d[0] else 2) if mask==3 else 0
   out[since+D]=(int(np.sign(x[-1]-x[0])),mask,order)
'''+s[end:]
start=s.index(" pivot=9*side")
s=s[:start]+''' pivot=12*side+4*(Fm[:,0]+1)+Fm[:,1]
 both=Fm[:,1]==3
 ids={v:j for j,v in enumerate(t)}
 lag=np.array([ids.get(v-7*D,-1) for v in t])
 paired=(lag>=0)&both&both[lag]&avail&avail[lag]
 order=Fm[:,2]
 codes={"displacement":3*side+Fm[:,0]+1,"unordered":3*pivot,"ordered":3*pivot+order,
        "pair_ordered":3*pivot+np.where(paired,order,0),"pair_lagged":3*pivot+np.where(paired,order[lag],0)}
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
   cmp="unordered" if k=="ordered" else "pair_lagged" if k=="pair_ordered" else "twin"
   pq=pred[cmp][sel]; base=(pq>th)==yy
   diff=good.astype(int)-base.astype(int); loss=(pq-yy)**2-(pp-yy)**2
   dd=lambda z:z[i].sum(1)
   boots=50*(dd(M@(diff*yy))/dd(M@yy)+dd(M@(diff*~yy))/dd(M@~yy))
   sc[k]=dict(ba=50*float(good[yy].mean()+good[~yy].mean()),brier=float(np.square(pp-yy).mean()),repair=int(((v!=ref)&good).sum()),harm=int(((v!=ref)&~good).sum()),cmp=cmp,delta_ba_ci=np.quantile(boots,[.025,.975]).tolist(),gain_brier_ci=np.quantile(dd(M@loss)/den,[.025,.975]).tolist())
  out[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),both=int((sel&avail&both).sum()),paired=int((sel&paired).sum()),scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
exec(compile(s,"<pinned_D1_m1_parent>","exec"),{"__name__":"__main__"})
