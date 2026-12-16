from pathlib import Path
from hashlib import sha1
import sys
p=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()=="06b2f03655e1294c359f96c3c0720851aa746cfa"
code=p.decode()
old="return int(np.sign(np.log(close[-1]))),pressure(d),pressure(rot)"
assert code.count(old)==1
code=code.replace(old,'''u=np.r_[0.,np.log(close)]
 lo=np.flatnonzero(u==u.min());hi=np.flatnonzero(u==u.max())
 alias=0 if u.min()==u.max() else int(lo[0]<hi[-1])-int(hi[0]<lo[-1])
 return int(np.sign(np.log(close[-1]))),pressure(d),pressure(rot),alias''').replace("else (0,0,0)","else (0,0,0,0)")
insert="  out[year]=dict("
code=code.replace(insert,'''  a0=Fm[sel,0]; pv=Fm[sel,1]
  cp=pred["pressure"][sel]>th; cd=pred["displacement"][sel]>th
  g1=cp==yy;g0=cd==yy; changed=cp!=cd
  part={"equal":a0==pv,"opposite":a0*pv<0,"one_zero":(a0!=pv)&(a0*pv==0)}
  assert np.column_stack(list(part.values())).sum(1).min()==1 and np.column_stack(list(part.values())).sum(1).max()==1
  d=g1.astype(int)-g0.astype(int); scale=np.where(yy,50/yy.sum(),50/(~yy).sum())
  by={k:dict(n=int(g.sum()),repair=int((g&changed&g1).sum()),harm=int((g&changed&g0).sum()),ba_contribution=float((scale*d*g).sum())) for k,g in part.items()}
  delta=sc["pressure"]["ba"]-sc["displacement"]["ba"]
  assert abs(delta-sum(g["ba_contribution"] for g in by.values()))<1e-10
  out[year]=dict(groups=by,delta_vs_displacement=delta,exact_alias_differences=int((Fm[sel,1]!=Fm[sel,3]).sum()),''')
exec(compile(code,"<pinned_pressure>","exec"),{"__name__":"__main__"})
