import runpy,sys,json
import numpy as np
_,pilot,*args=sys.argv;sys.argv=[pilot,*args]
r=runpy.run_path(pilot)
ev,m,p,y,base,arms=(r[k] for k in ("ev","m","p","y","base","arms"))
rel=arms["rel"]>p;lag=arms["lag"]>p
assert sum(ev)==177
def ba(h,z):
    return float((h[z&y].mean()+(~h[z&~y]).mean())/2)
def deltas(z):
    return [ba(rel,z)-ba(base,z),ba(lag,z)-ba(base,z),ba(rel,z)-ba(lag,z)]
month={str(k):deltas(ev&(m!=k)) for k in np.unique(m[ev])}
one=[]
for i in np.flatnonzero(ev&(base!=rel)):
    mask=ev.copy();mask[i]=False
    one.append(deltas(mask))
classwise={str(c):[int(sum(ev&(y==c)&(base!=rel)&(rel==y))),int(sum(ev&(y==c)&(base!=rel)&(rel!=y)))] for c in (0,1)}
print(json.dumps(dict(full=deltas(ev),month=month,one_min=np.min(one,0).tolist(),one_max=np.max(one,0).tolist(),
    one_nonpos=int(sum(a[0]<=0 for a in one)),classwise=classwise),sort_keys=True))
