from pathlib import Path
from hashlib import sha1
import sys
parent=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b"
s=parent.decode()
start=s.index(" out={}\n for year")
s=s[:start]+''' P=np.stack([pred[k] for k in ("twin","only","h1")],axis=1)
 ix=np.flatnonzero(test)
 def route(answers,mode):
  errors=(P>thr[:,None])!=answers[:,None];brier=(P-answers[:,None])**2
  r=np.zeros(len(t),int)
  for j in ix:
   if not avail[j]:continue
   closed=t[j]-D
   ii=np.flatnonzero(test&avail&(t>closed-28*D)&(t<=closed))
   if len(ii)<20:continue
   assert ii[-1]<j
   if mode=="balanced":
    a=answers[ii]
    if not(a.any() and (~a).any()):continue
    cost=.5*(errors[ii[a]].mean(0)+errors[ii[~a]].mean(0))
   else:cost=(errors if mode=="raw" else brier)[ii].mean(0)
   r[j]=int(np.argmin(cost))
  return r
 ids={k:route(y,k) for k in ("balanced","raw","brier")}
 j=ix[len(ix)//2];m=y.copy();m[j]=~m[j]
 for k,a in ids.items():np.testing.assert_array_equal(a[:j+1],route(m,k)[:j+1])
 ps={"twin":p,**{k:P[np.arange(len(t)),a] for k,a in ids.items()}}
 rng=np.random.default_rng(20261216);out={}
 for year in (2020,2021):
  sel=(t>=ep(f"{year}-01-01"))&(t<ep(f"{year+1}-01-01"))
  yy=y[sel]; th=thr[sel];ref=p[sel]>th
  ba=lambda good:50*float(good[yy].mean()+good[~yy].mean())
  scores={};gf={}
  for k,raw in ps.items():
   q=raw[sel];v=q>th;good=v==yy;gf[k]=good
   scores[k]=dict(ba=ba(good),brier=float(np.square(q-yy).mean()),repair=int(((v!=ref)&good).sum()),harm=int(((v!=ref)&~good).sum()))
  month=t[sel].astype("datetime64[s]").astype("datetime64[M]")
  M=np.array([month==b for b in np.unique(month)],dtype=np.int64)
  i=rng.integers(len(M),size=(4096,len(M)));tot=lambda a:a[i].sum(1)
  cnt=[tot(M@v.astype(int)) for v in (yy,~yy)]
  cis={}
  for k in ("raw","brier","twin"):
   d=gf["balanced"].astype(int)-gf[k].astype(int)
   z=50*sum(tot(M@(d*v))/c for v,c in zip((yy,~yy),cnt))
   cis[k]=np.quantile(z,[.025,.975]).tolist()
  out[year]=dict(n=int(sel.sum()),choices={k:np.bincount(a[sel],minlength=3).tolist() for k,a in ids.items()},scores=scores,ci=cis)
 print(json.dumps(out,indent=2))
if __name__=="__main__":main()
'''
exec(compile(s,"<pinned_D1_m1_parent>","exec"),{"__name__":"__main__"})
