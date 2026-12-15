from pathlib import Path
from hashlib import sha256
import sys,json
import numpy as np
from scipy.optimize import minimize_scalar
def read(p,pin):
    p=Path(p); assert sha256(p.read_bytes()).hexdigest()==pin
    with np.load(p) as x:return dict(x)
a=read(sys.argv[1],"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
b=read(sys.argv[2],"a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01")
for k in ('t','y','prior','cut'):np.testing.assert_equal(a[k],b[k])
t=a['t'];origin=t-3600
assert len(t)==43800 and (t%3600==0).all() and (np.diff(t)>0).all() and t.max()<1640995200
Y=a['y']; base=a['cut']>a['prior']
V=np.stack([b[k]>a['prior'] for k in ('min15','min5','only_h1')])
d=(V!=base).any(0)
def h(x):
    x=np.asarray(x);y=np.clip(x,1e-300,1-1e-15)
    return -x*np.log2(y)-(1-x)*np.log2(1-y)
def info(r,p,q):
    return h(r*p+(1-r)*q)-r*h(p)-(1-r)*h(q)
for r in [.1,.4,.5]:
    assert abs(info(r,.5,.5))<1e-12
    assert abs(info(r,1,0)-h(r))<1e-12
R={}
for yr in (2020,2021,'pool'):
    ys=origin.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
    m=np.isin(ys,(2020,2021)) if yr=='pool' else ys==yr
    y=Y[m];h0=(base[m]==y);w=np.where(y,.5/sum(y),.5/sum(~y))
    c=float(w@h0);aa=float(w@(d[m]&~h0));bb=float(w@(d[m]&h0));mass=aa+bb
    assert 0<aa<=bb
    rho=aa/mass
    val={}
    for end in (.58,.60,.62):
        gain=end-c
        assert gain>0
        if gain>aa:
            val[end]={'feasible':False}
            continue
        def qfun(p):return np.clip((aa*p-gain)/bb,0,1)
        def f(p):return info(rho,p,qfun(p))
        lo=gain/aa;hi=min(1.,(gain+bb)/aa)
        sol=minimize_scalar(f,bounds=(lo,hi),method='bounded',options={'xatol':1e-11})
        p=min([lo,hi,sol.x],key=f);q=float(qfun(p));best=float(f(p))
        grid=np.linspace(lo,hi,2001); values=f(grid)
        assert np.min(np.diff(values,2))>-1e-10
        assert -1e-10 <= np.min(values)-best <1e-7
        assert abs(aa*p-bb*q-gain)<1e-10
        activation=aa*p+bb*q
        val[end]=dict(feasible=True,p=p,q=q,bits_per_disagreement=best,bits_per_origin=mass*best,
                      flip_mass=activation,repair_precision=aa*p/activation,
                      no_harm_p=lo,no_harm_bits_per_origin=mass*float(info(rho,lo,0)))
    R[yr]=dict(n=len(y),cut=c,disagree=int(sum(d[m])),available_repair=aa,available_harm=bb,targets=val)
print(json.dumps(R,indent=2))
