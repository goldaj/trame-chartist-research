import runpy,sys,contextlib,io,json
import numpy as np
p=sys.argv.pop(1)
with contextlib.redirect_stdout(io.StringIO()):
    z=runpy.run_path(p)
t=z["test"]; y=z["yy"][t];b=z["b0"][t];thr=z["pp"][t]
r=z["arms"]["level"][t];q=z["arms"]["TWIN"][t]
pred=r>thr
mo=z["orig"][t].astype("datetime64[s]").astype("datetime64[M]").astype(int)
quarter=mo//3
out={}
for k in np.unique(quarter):
    w=quarter==k
    out[int(k-quarter.min()+1)]={"n":int(w.sum()),"fixes":int(((pred==y)&(b!=y)&w).sum()),"harms":int(((pred!=y)&(b==y)&w).sum()),"delta_ba_drop":float(z["ba"](pred[~w],y[~w])-z["ba"](b[~w],y[~w])),"delta_brier_drop":float(np.mean((r[~w]-y[~w])**2-(q[~w]-y[~w])**2))}
print(json.dumps(out))
