from pathlib import Path
from hashlib import sha1
import sys
a=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(a)}\0".encode()+a).hexdigest()=="e7f10f315261c42d0c0324501eac38d6bacb5002"
src=a.decode()
i0=src.index("  ii=np.flatnonzero")
i1=src.index("  if not len(ii):",i0)
src=src[:i0]+'''  if mode=="delay7":t0-=7*D
  lo=t.searchsorted(t0-30*D,side="right"); hi=t.searchsorted(t0,side="right")
  ii=lo+np.flatnonzero(eligible[lo:hi])
'''+src[i1:]
i0=src.index("def minute_hours")
src=src[:i0]+''' f=replay(t,D,p,side,group,r,active,active,test,"frozen")
 g=replay(t,D,p,side,group,z,active,active,test,"frozen")
 np.testing.assert_array_equal(f,g)
'''+src[i0:]
i0=src.index(' pred={"cut":p}')
src=src[:i0]+''' names=("m1","m5","displacement")
 modes=("online","delay7","frozen")
 pred={(k,m):replay(t,h,p,side,q,y-p,elig,avail,test,m) for k,q in zip(names,codes) for m in modes}
 result={}
 for year in (2020,2021):
  sel=(t>=ep(f"{year}-01-01"))&(t<ep(f"{year+1}-01-01")); yy=y[sel]; th=thr[sel]
  month=t[sel].astype("datetime64[s]").astype("datetime64[M]")
  M=np.asarray([month==k for k in np.unique(month)],dtype=np.int64)
  i=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
  dd=lambda z:z[i].sum(1)
  N0,N1=dd(M@~yy),dd(M@yy)
  score=lambda q: float(50*(q[yy].mean()+q[~yy].mean()))
  base=p[sel]; good=(base>th)==yy
  stats={}
  for k in names:
   prob={m:pred[k,m][sel] for m in modes}
   C={m:(prob[m]>th)==yy for m in modes}
   L={m:(prob[m]-yy)**2 for m in modes}
   perf={m:dict(ba=score(C[m]),brier=float(L[m].mean()),repair=int((C[m]&~good).sum()),harm=int((~C[m]&good).sum())) for m in modes}
   I={}
   for m in modes[1:]:
    z=C["online"].astype(int)-C[m].astype(int)
    ba=50*(dd(M@(z*yy))/N1+dd(M@(z*~yy))/N0)
    brier=dd(M@(L[m]-L["online"]))/(N0+N1)
    I[m]=dict(ba=np.quantile(ba,[.025,.975]).tolist(),gain_brier=np.quantile(brier,[.025,.975]).tolist())
   stats[k]=dict(scores=perf,ci_vs_immediate=I)
  result[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),cut=dict(ba=score(good),brier=float(((base-yy)**2).mean())),families=stats)
 print(json.dumps({"train_n":int(initial.sum()),"years":result},indent=2))
if __name__=="__main__":main()
'''
exec(compile(src,"<pinned_H1_feedback>", "exec"),{"__name__":"__main__"})
