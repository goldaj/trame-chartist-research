from pathlib import Path
from hashlib import sha1
import sys
parent=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="4c4f477cbea2662b4da37e397dcf837ebc9bfe07"
s=parent.decode()
start=s.rindex(" out={}\n for year")
s=s[:start]+''' out={};rng=np.random.default_rng(20261216)
 for yr in (2020,2021):
  sel=(t>=ep(f"{yr}-01-01"))&(t<ep(f"{yr+1}-01-01"));yy=y[sel]; th=thr[sel]
  q=p[sel];ref=q>th;bad=ref!=yy
  w=np.where(yy,50/yy.sum(),50/(~yy).sum())*bad
  base=50*float((~bad)[yy].mean()+(~bad)[~yy].mean())
  reach=np.any(np.array([(raw[sel]>th)!=ref for raw in pred.values()]),axis=0)
  counts=(f[sel,:2]!=2).sum(1)
  av=avail[sel];h=t[sel].astype("datetime64[s]").astype("datetime64[M]").astype(int)
  marg=np.searchsorted(np.quantile(np.abs(q[av]-th[av]),[.25,.5,.75]),np.abs(q-th),side="right")
  cell=h*8+ref*4+marg
  od={}
  for k,n in [("both",2),("any",1)]:
   active=av&(counts>=n); sims=np.zeros(1024)
   for c in np.unique(cell[active]):
    ids=np.flatnonzero(av&(cell==c));k0=int((active&(cell==c)).sum())
    if k0==len(ids):sims+=w[ids].sum()
    else:sims+=np.fromiter((w[rng.choice(ids,k0,replace=False)].sum() for _ in range(len(sims))),float,len(sims))
   gain=float(w[active].sum())
   od[k]={"active":int(active.sum()),"all_repairs":int((active&bad).sum()),
     "menu_repairs":int((active&bad&reach).sum()),"all_oracle":base+gain,
     "menu_oracle":base+float(w[active&reach].sum()),"activation_placebo_p95":base+float(np.quantile(sims,.95)),
     "activation_placebo_upper":float((sims>=gain-1e-12).mean())}
  out[yr]={"n":int(sel.sum()),"cut":base,"arms":od}
 print(json.dumps(out,indent=2))
if __name__=="__main__":main()
'''
exec(compile(s,"<pinned_H1_mphase_parent>","exec"),{"__name__":"__main__"})
