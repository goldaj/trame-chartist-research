from pathlib import Path
import sys
import hashlib
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="14bb80764480261ed140e6e6047fcc16bd7c330647a9bbcc641873a13f186cc1"
s=src.read_text().split('X=np.log([G[d] for d in D])')[0]
s+='''
p=np.log([G[d] for d in D]);v=np.log([NAV.get(d,np.nan) for d in D])
b=v-p;x=np.diff(p);y=np.diff(v);dx=np.diff(b)
ok=np.isfinite(y)&(delta<=5)
np.testing.assert_allclose(y[ok],(x+dx)[ok],atol=1e-14)
strict=np.sign(x);alt=np.sign(y)
sign5=lambda z:np.where(abs(z)<.0005,0,np.sign(z))
S=sign5(x);T=sign5(y)
a=abs(x)>abs(b[:-1])+abs(b[1:]);f=abs(x)>abs(dx)
assert np.all(~a[ok]|f[ok]) and np.all(~f[ok]|(strict[ok]==alt[ok]))
r={}
for name,lo,hi in [('2005–14',2005,2015),('2015–19',2015,2020),('2020–21',2020,2022)]:
    z=ok&(t[1:]>=np.datetime64(str(lo)))&(t[1:]<np.datetime64(str(hi)))
    r[name]=dict(n=int(sum(z)),opposite=int(sum(z&(strict*alt<0))),one_zero=int(sum(z&(strict!=alt)&((strict==0)|(alt==0)))),
                  same=int(sum(z&(strict==alt))),band_different=int(sum(z&(S!=T))),band_opposite=int(sum(z&(S*T<0))),
                  certified_diff=int(sum(z&f)),certified_sum=int(sum(z&a)),median_abs_basis_bp=float(np.median(abs(b[1:][z]))*1e4),
                  median_abs_delta_bp=float(np.median(abs(dx[z]))*1e4))
print(json.dumps(dict(pins=pins,out=r),indent=2))
'''
exec(compile(s,str(src),'exec'))
