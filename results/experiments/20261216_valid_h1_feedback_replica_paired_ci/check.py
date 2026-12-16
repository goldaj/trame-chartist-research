from pathlib import Path
from hashlib import sha1
import sys
parent=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="17f6028ad79ffc5875b33f57782bf98915ba7a77"
s=parent.decode()
needle=" print(json.dumps(out,indent=2))"
audit=''' rng=np.random.default_rng(20261216)
 for yr in (2020,2021):
  sel=(t>=ep(f"{yr}-01-01"))&(t<ep(f"{yr+1}-01-01"))
  yy=y[sel];ref=td[sel]
  q=arms["count7"][0][sel];d=((q>thr[sel])==yy).astype(int)-(ref==yy).astype(int)
  b=(p[sel]-yy)**2-(q-yy)**2
  months=t[sel].astype("datetime64[s]").astype("datetime64[M]")
  M=np.array([months==k for k in np.unique(months)],dtype=np.int64)
  i=rng.integers(len(M),size=(8192,len(M)));ss=lambda x:x[i].sum(1)
  c1=M@yy.astype(int);c0=M@(~yy).astype(int);d1=M@(d*yy);d0=M@(d*~yy)
  g=50*(ss(d1)/ss(c1)+ss(d0)/ss(c0))
  loo=50*((d1.sum()-d1)/(c1.sum()-c1)+(d0.sum()-d0)/(c0.sum()-c0))
  loss=ss(M@b)/ss(M.sum(1))
  semesters=[float(50*(d1[h].sum()/c1[h].sum()+d0[h].sum()/c0[h].sum())) for h in (slice(0,6),slice(6,12))]
  out[yr]["paired"]={"ba_ci":np.quantile(g,[.025,.975]).tolist(),"brier_ci":np.quantile(loss,[.025,.975]).tolist(),
     "leave_one":[float(loo.min()),float(loo.max())],"semesters":semesters}
'''
assert s.count(needle)==1
exec(compile(s.replace(needle,audit+needle),"<VALID_H1_feedback_pair>","exec"),{"__name__":"__main__"})
