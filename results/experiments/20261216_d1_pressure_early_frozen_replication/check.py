from pathlib import Path
from hashlib import sha1
import sys
p=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()=="06b2f03655e1294c359f96c3c0720851aa746cfa"
code=p.decode()
start=code.index(' pred={"twin":p}')
stop=code.index('  sel=(t>=ep',start)
code=code[:start]+''' out={}; training={}
 for year in (2018,2019):
  lo=ep(f"{year}-01-01");hi=ep(f"{year+1}-01-01")
  test=(t>=lo)&(t<hi);initial=(t<lo-20*D)&avail
  assert test.any() and initial.any()
  training[year]=int(initial.sum())
  elig=initial|(test&avail)
  pred={"twin":p}
  for k,raw in codes.items():pred[k]=replay(t,h,p,side,raw,y-p,elig,avail,test,"online")
'''+code[stop:]
code=code.replace('"train_n":int(initial.sum())','"train_n":training')
insert="  out[year]=dict("
code=code.replace(insert,'''  pp=pred["pressure"][sel]
  gp=(pp>th)==yy
  low_ballots=50*(dd(M@(gp&yy))/dd(M@yy)+dd(M@(gp&~yy))/dd(M@~yy))
  out[year]=dict(absolute_lower95=float(np.quantile(low_ballots,.05)),''')
exec(compile(code,"<pinned_pressure_early_support>","exec"),{"__name__":"__main__"})
