import json,sys
from hashlib import sha1,sha256
from pathlib import Path
import numpy as np
b=Path(sys.argv[1]).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
B={"__name__":"__frozen__"};exec(b,B)
c,a=B["read"]("H1",Path("input"),3600);keep=c<int(np.datetime64("2022-01-01","s").astype("int64"));c=c[keep];a=a[keep]
assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
t,h,y,p,thr,test,ok,tr,F,amp,valid=B["load_all"]("H1",c,a)
assert h==3600
j,v=B["exact"](t,t[:,None]-np.arange(24,0,-1)*h)
ready=(v&valid[j]).all(1)&valid
fit=tr&ready
assert (t[j[ready]]<=t[ready,None]-h).all()
cuts=np.quantile(amp[fit],[.25,.5,.75])
mag24=np.median(amp[j],axis=1)
clim=np.quantile(mag24[fit],[1/3,2/3])
tod=((t-h)//3600%24)//8
last,has_last=B["exact"](t,t-h)
week,has_week=B["exact"](t,t-7*24*h)
assert (t[last[has_last]]<=t[has_last]-h).all()
ok2=ready&has_last&has_week&ready[week]&valid[last]
q=np.digitize(amp,cuts)
scale=np.digitize(mag24,clim)
C={"recent":scale,"week_lag":scale[week],"last_amp":q[last],"flat":np.zeros(len(t),int)}
def probs(ctx):
 K=np.ones((4,4))
 mask=fit&ok2
 np.add.at(K,(ctx[mask],q[mask]),1)
 return (K/K.sum(1,keepdims=True))[ctx]
P={k:probs(v) for k,v in C.items()}
out={}
for yr in (2020,2021):
 sel=test&ok2&(t.astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(str(yr),"Y"))
 ref=(p[sel]>thr[sel])==y[sel]
 A=q[sel]
 month=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 by={}
 for k,u in P.items():
  g=u[sel];hit=g.argmax(1)==A;hitj=hit&ref
  by[k]=dict(exact_pct=float(100*hitj.mean()),n_exact=int(hitj.sum()),amp_ba=float(25*sum(hit[A==i].mean() for i in range(4))),
    n_exact_by_class=np.bincount(A[hitj],minlength=4).tolist(),n_emitted=np.bincount(g.argmax(1),minlength=4).tolist(),logloss=float(-np.log(g[np.arange(len(A)),A]).mean()))
 joint=lambda k:(P[k][sel].argmax(1)==A)&ref
 for k in ("week_lag","last_amp","flat"):
  z=joint("recent").astype(int)-joint(k)
  leave=[100*z[month!=m].mean() for m in np.unique(month)]
  by[k]["gain_recent_without_month_minmax"]=[float(min(leave)),float(max(leave))]
  by[k]["net_recent_by_month"]=[int(z[month==m].sum()) for m in np.unique(month)]
 out[yr]=dict(n=int(sel.sum()),n_by_class=np.bincount(A,minlength=4).tolist(),arms=by)
print(json.dumps(out,indent=2))
