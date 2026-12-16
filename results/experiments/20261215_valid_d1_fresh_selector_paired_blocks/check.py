from pathlib import Path
from hashlib import sha1
import sys
parent=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="9e396528e38b1afd24cdda79909dff1a7519a644"
src=parent.decode()
audit=''' rng=np.random.default_rng(20261215)
 for yr in (2020,2021):
  sel=(t>=ep(f"{yr}-01-01"))&(t<ep(f"{yr+1}-01-01"))
  yy=y[sel]; th=thr[sel]
  mm=t[sel].astype("datetime64[s]").astype("datetime64[M]")
  M=np.array([mm==mon for mon in np.unique(mm)],dtype=np.int64)
  i=rng.integers(len(M),size=(8192,len(M)))
  pp=ps["fresh"][sel]; good=(pp>th)==yy
  cnt1=M@yy.astype(int);cnt0=M@(~yy).astype(int);n=M.sum(1)
  assert len(M)==12
  for k in ("twin","late"):
   qp=ps[k][sel];d=good.astype(int)-((qp>th)==yy).astype(int)
   gain=(qp-yy)**2-(pp-yy)**2
   p=M@(d*yy);q=M@(d*~yy);ls=M@gain
   total=lambda c:c[i].sum(1)
   delta=50*(total(p)/total(cnt1)+total(q)/total(cnt0))
   dif=total(ls)/total(n)
   loo=50*((p.sum()-p)/(cnt1.sum()-cnt1)+(q.sum()-q)/(cnt0.sum()-cnt0))
   contribution=50*(p/cnt1.sum()+q/cnt0.sum())
   m=p+q
   out[yr][f"paired_{k}"]=dict(
     signed_months=[int((m>0).sum()),int((m==0).sum()),int((m<0).sum())],
     net=int(m.sum()),best_month_contribution=float(contribution.max()),sum_contributions=float(contribution.sum()),
     best_month=str(np.unique(mm)[contribution.argmax()]), leave_one=[float(loo.min()),float(loo.max())],
     ba_ci=np.quantile(delta,[.025,.975]).tolist(),brier_gain=float(gain.mean()),
     brier_ci=np.quantile(dif,[.025,.975]).tolist())
'''
needle=" print(json.dumps(out,indent=2))"
assert src.count(needle)==1
exec(compile(src.replace(needle,audit+needle),"<pinned_D1_selector_audit>","exec"),{"__name__":"__main__"})
