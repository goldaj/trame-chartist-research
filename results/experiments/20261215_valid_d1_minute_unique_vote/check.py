from pathlib import Path
from hashlib import sha1
import sys
parent=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b"
src=parent.decode()
start=src.index(" out={}\n for year")
src=src[:start]+''' out={}
 rng=np.random.default_rng(20261215)
 for year in (2020,2021):
  sel=(t>=ep(f"{year}-01-01"))&(t<ep(f"{year+1}-01-01"))
  yy=y[sel]; th=thr[sel];ref=p[sel]>th
  vote={key:pp[sel]>th for key,pp in pred.items()}
  no_other=(vote["only"]==ref)&(vote["h1"]==ref)
  universe=no_other&avail[sel]
  unique=universe&(vote["m1"]!=ref)
  wrong=yy!=ref
  w=np.where(yy,50/yy.sum(),50/(~yy).sum())*wrong
  g0=(~no_other)&wrong
  ba=50*float((~wrong)[yy].mean()+(~wrong)[~yy].mean())
  oracle=ba+float(w[g0].sum())
  mar=np.abs(p[sel]-th)
  bounds=np.quantile(mar[universe],[1/3,2/3])
  tier=np.searchsorted(bounds,mar,side="right")
  month=t[sel].astype("datetime64[s]").astype("datetime64[M]").astype(int)
  cell=month*6+3*ref+tier
  sims=np.zeros(4096)
  for z in np.unique(cell[unique]):
   pop=np.flatnonzero(universe&(cell==z)); k=int((unique&(cell==z)).sum())
   assert 0<k<=len(pop)
   if k==len(pop):sims+=w[pop].sum()
   else:
    sims+=np.fromiter((w[rng.choice(pop,size=k,replace=False)].sum() for _ in range(len(sims))),float,len(sims))
  gain=float(w[unique].sum())
  out[year]=dict(n=int(sel.sum()),base=ba,oracle_menu=oracle,oracle_with_m1=oracle+gain,
     unique_flips=int(unique.sum()),unique_repairs=int((unique&wrong).sum()),m1_gain=gain,
     placebo_p95=float(np.quantile(sims,.95)),placebo_upper=float((sims>=gain-1e-12).mean()))
 print(json.dumps(out,indent=2))
if __name__=="__main__":main()
'''
exec(compile(src,"<pinned_D1_m1_parent>","exec"),{"__name__":"__main__"})
