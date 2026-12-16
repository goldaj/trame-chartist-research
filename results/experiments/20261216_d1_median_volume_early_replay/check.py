from pathlib import Path
from hashlib import sha1
import sys
a=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(a)}\0".encode()+a).hexdigest()=="9fcfcd0815d4cd41f0c1122c5b7587e988722e39"
s=a.decode()
i=s.index(' pred={"twin":p}')
j=s.index('  sel=(t>=ep',i)
s=s[:i]+''' out={}; training={}
 for year in (2018,2019):
  lo=ep(f"{year}-01-01");hi=ep(f"{year+1}-01-01")
  test=(t>=lo)&(t<hi);initial=(t<lo-20*D)&avail
  assert test.any() and initial.any()
  training[year]=int(initial.sum())
  elig=initial|(test&avail)
  pred={"twin":p}
  for k,raw in codes.items():pred[k]=replay(t,h,p,side,raw,y-p,elig,avail,test,"online")
'''+s[j:]
s=s.replace('"train_n":int(initial.sum())','"train_n":training')
s=s.replace('  out[year]=dict(','''  gp=(pred["median_volume"][sel]>th)==yy
  low_ballots=50*(dd(M@(gp&yy))/dd(M@yy)+dd(M@(gp&~yy))/dd(M@~yy))
  out[year]=dict(absolute_lower95=float(np.quantile(low_ballots,.05)),''')
exec(compile(s,"<pinned_volume_early_support>","exec"),{"__name__":"__main__"})
