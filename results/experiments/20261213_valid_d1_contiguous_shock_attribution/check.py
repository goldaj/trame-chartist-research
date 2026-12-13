import argparse,runpy,json,hashlib
import numpy as np
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('frozen_backtest')
p.add_argument('--sha256',required=True)
a=p.parse_args()
assert hashlib.sha256(Path(a.frozen_backtest).read_bytes()).hexdigest()==a.sha256
r=runpy.run_path(a.frozen_backtest)
y,t,when,prior,pred,ct,hist=(r[k] for k in ('y','t','when','s','pred','ct','hist'))
use=when>=1483228800
assert np.array_equal(t,when[use]) and len(t)==1826 and t[-1]<1640995200
x,z=ct[use],hist[use]
diff=x[:,0]!=z[:,0]
mar=np.abs(x[:,1]-z[:,1])>1e-12
parts={'changed_certificate':diff,'same_certificate_changed_margin':~diff&mar,'both_same':~diff&~mar}
assert np.all(sum(m.astype(int) for m in parts.values())==1)
w=np.where(y,0.5/y.sum(),0.5/(~y).sum())
dc,dh,dt=[pred[k]>prior for k in ('contiguous','hist','twin')]
c,h,b=[(v==y).astype(int) for v in (dc,dh,dt)]
assert [round(100*np.sum(v*w),3) for v in (c,h,b)]==[54.046,53.198,54.521]
out={}
for name,m in parts.items():
    out[name]=dict(n=int(m.sum()),disagreement_vs_history=int(((dc!=dh)&m).sum()),
         disagreement_vs_twin=int(((dc!=dt)&m).sum()),points_vs_history=float(100*np.sum(w[m]*(c-h)[m])),
         points_vs_twin=float(100*np.sum(w[m]*(c-b)[m])))
for f,ref in [('points_vs_twin',b),('points_vs_history',h)]:
    assert np.isclose(sum(row[f] for row in out.values()),100*(w*(c-ref)).sum())
print(json.dumps(out,indent=2))
