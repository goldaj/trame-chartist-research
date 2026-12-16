from pathlib import Path
from hashlib import sha1
import sys
p=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()=="06b2f03655e1294c359f96c3c0720851aa746cfa"
code=p.decode()
insert="  out[year]=dict("
assert code.count(insert)==1
code=code.replace(insert,'''  good=(pred["pressure"][sel]>th)==yy
  make_ba=lambda indices:50*(good[indices&yy].mean()+good[indices&~yy].mean())
  counts=M@yy; other=M@~yy; pos=M@(good&yy); neg=M@(good&~yy)
  idx=np.random.default_rng(20261216).integers(len(M),size=(8192,len(M)))
  add=lambda z:z[idx].sum(1)
  bs=50*(add(pos)/add(counts)+add(neg)/add(other))
  loo=[make_ba(~(groups==k)) for k in np.unique(groups)]
  mid=t[sel]<ep(f"{year}-07-01")
  ba=make_ba(np.ones(len(yy),bool))
  w=[50/int(yy.sum()),50/int((~yy).sum())]
  flips=[max(0,int(np.floor((ba-60)/z+1e-12))+1) for z in w]
  out[year]=dict(absolute_lower95=float(np.quantile(bs,.05)),boot_ABA95=np.quantile(bs,[.025,.975]).tolist(),loo=[min(loo),max(loo)],loo_over_60=int(sum(i>=60 for i in loo)),semester=[make_ba(mid),make_ba(~mid)],remove_correct_to_below_60=flips,''')
exec(compile(code,"<pinned_pressure>","exec"),{"__name__":"__main__"})
