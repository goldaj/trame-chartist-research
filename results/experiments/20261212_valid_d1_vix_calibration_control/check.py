import runpy,sys,json
import numpy as np
_,pilot,grammar,prefix=sys.argv
sys.argv=[pilot,grammar,prefix];a=runpy.run_path(pilot)
arms,stat,ev,y,p,o=[a[k] for k in ("arms","stat","ev","y","p","o")]
v,w=arms["slope"],arms["constant"]
sv,bv=stat(v);sw,bw=stat(w)
h=v>p;k=w>p
co=o.astype("datetime64[s]").astype("datetime64[Y]").astype(str)
def stat_set(keep):
    z=y[keep];x=h[keep];u=k[keep]
    return float((x[z].mean()+(~x[~z]).mean()-u[z].mean()-(~u[~z]).mean())/2)
l=(v[ev]-y[ev])**2-(w[ev]-y[ev])**2
idx=a["idx"];rows=a["draw"];n=len(a["keys"])
s=np.bincount(idx,weights=l,minlength=n)
c=np.bincount(idx,minlength=n)
out=dict(n=int(ev.sum()),ba_gain=float(sv-sw),ba_ci=list(np.quantile(bv-bw,[.025,.975])),
    brier_move=float(l.mean()),brier_ci=list(np.quantile(s[rows].sum(1)/c[rows].sum(1),[.025,.975])),
    fixed=int(sum(ev&(h==y)&(k!=y))),harmed=int(sum(ev&(h!=y)&(k==y))),
    leaveyear={yy:stat_set(ev&(co!=yy)) for yy in sorted(set(co[ev]))})
print(json.dumps(out,sort_keys=True))
