import runpy,sys,json
import numpy as np
_,pilot,grammar,prefix=sys.argv;sys.argv=[pilot,grammar,prefix];a=runpy.run_path(pilot)
ev,block,o,y,arms,draw,idx,keys=[a[k] for k in ("ev","block","o","y","arms","draw","idx","keys")]
assert ev.sum()==748
yy=y[ev];f=arms["strict"][ev];p=arms["constant"][ev]
z=(f-yy)**2-(p-yy)**2
z2=(f-yy)**2-(arms["TWIN"][ev]-yy)**2
months=np.bincount(idx,weights=z,minlength=len(keys));months2=np.bincount(idx,weights=z2,minlength=len(keys))
count=np.bincount(idx,minlength=len(keys));m=count[draw].sum(1)
b1=months[draw].sum(1)/m;b2=months2[draw].sum(1)/m
yr=o[ev].astype("datetime64[s]").astype("datetime64[Y]").astype(str)
on=np.array([block[t][0] for t in o[ev]])
out=dict(delta=float(z.mean()),diff_ci=list(np.quantile(b1,[.025,.975])),
         raw_delta=float(z2.mean()),raw_ci=list(np.quantile(b2,[.025,.975])),
         remove_year={ys:float(z[yr!=ys].mean()) for ys in set(yr)},
         open_contrib=float(z[on].sum()/len(z)),closed_contrib=float(z[~on].sum()/len(z)))
print(json.dumps(out,sort_keys=True))
