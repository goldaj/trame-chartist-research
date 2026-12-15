from pathlib import Path
from hashlib import sha1
import sys
parent=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b"
src=parent.decode()
start=src.index(" out={}\n for year")
src=src[:start]+''' P=np.stack([pred[k] for k in ("twin","only","h1")],axis=1)
 ix=np.flatnonzero(test)
 def route(answers,delay):
  losses=np.square(P-answers[:,None]);r=np.zeros(len(t),int)
  for j in ix:
   if not avail[j]:continue
   closed=t[j]-(delay+1)*D
   iset=np.flatnonzero(test&avail&(t>closed-28*D)&(t<=closed))
   if len(iset)<20:continue
   assert int(iset.max())<j
   r[j]=int(np.argmin(losses[iset].mean(0)))
  return r
 fresh=route(y,0);late=route(y,7)
 j=ix[len(ix)//2];m=y.copy();m[j]=~m[j]
 np.testing.assert_array_equal(fresh[:j+1],route(m,0)[:j+1])
 np.testing.assert_array_equal(late[:j+8],route(m,7)[:j+8])
 ps={"twin":p,"fresh":P[np.arange(len(t)),fresh],"late":P[np.arange(len(t)),late],"mix":P.mean(1)}
 out={}
 for year in (2020,2021):
  sel=(t>=ep(f"{year}-01-01"))&(t<ep(f"{year+1}-01-01"))
  yy=y[sel]; th=thr[sel];ref=p[sel]>th
  ba=lambda good:50*float(good[yy].mean()+good[~yy].mean())
  scores={}
  for k,raw in ps.items():
   q=raw[sel];v=q>th;good=v==yy
   scores[k]=dict(ba=ba(good),brier=float(np.square(q-yy).mean()),repair=int(((v!=ref)&good).sum()),harm=int(((v!=ref)&~good).sum()))
  oracle=ba(np.any((P[sel]>th[:,None])==yy[:,None],axis=1))
  out[year]=dict(n=int(sel.sum()),fresh_expert=np.bincount(fresh[sel],minlength=3).tolist(),switches=int((np.diff(fresh[sel])!=0).sum()),oracle=oracle,scores=scores)
 print(json.dumps(out,indent=2))
if __name__=="__main__":main()
'''
exec(compile(src,"<pinned_D1_m1_parent>","exec"),{"__name__":"__main__"})
