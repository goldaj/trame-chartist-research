from pathlib import Path
import sys
import hashlib
import json
import numpy as np
from research.token_grammar import triscope as tr
src,h1,mp,B,E,*dirs=map(Path,sys.argv[1:])
pins=['1233dfcca13d6bb5d095af7e965a5d9b1898b3e5810532196b5ddae719ec1520',
      '12a7d0e7a69b1136e3d222587f230609944e95fe8a98060f97383fb2edbae9fa',
      'c4a4fd3a75f3fba36751b1b131e1627792dd9a9f574a46934a73abc2bb104cb5',
      '804d03af291247826f76db51f898a87dc76fbe512a754abfa635541389415a41',
      'dd1c3577e0a5cdfd055603c4084ca2b5976ea56b7bfe12456a4a1b866d32a1ac']
assert [hashlib.sha256(z.read_bytes()).hexdigest() for z in (src,h1,mp,B,E)]==pins
t0=h1.read_text();i=t0.index('def archive():');j=t0.index('def feat(',i);exec(compile(t0[i:j],str(h1),'exec'))
def nat(f):
    m={}
    for row in json.loads(f.read_bytes()):
        o,c=int(row[0]),int(row[6])
        assert o%86400000==0 and 1577836800000<=o<1640995200000 and c==o+86400000-1
        t=(c+1)//1000
        if t<1640995200:
            z=float(row[4]);assert t not in m and np.isfinite(z) and z>0
            m[t]=float(np.log(z))
    return m
BBC=nat(B);EEC=nat(E);assert set(BBC)==set(EEC) and len(BBC)==730
native_t=np.array(sorted(BBC));Nv=np.array([[BBC[t],EEC[t]] for t in native_t])
s=src.read_text()
a=s.index('    a=np.ones');b=s.index('    f=Path',a)
s=s[:a]+s[b:]
a=s.index('    s,x=read(');b=s.index('    R={}',a)
s=s[:a]+'''    anchor=t-tr.DAY
    bt,bx,bad=archive()
    o=anchor[:,None]+tr.DAY*np.arange(-25,1)
    j=np.minimum(np.searchsorted(native_t,o),len(native_t)-1)
    q25=o[:,1:]-tr.H1
    k=np.minimum(np.searchsorted(bt,q25),len(bt)-1)
    O0=(native_t[j]==o).all(1);O1=(bt[k]==q25).all(1);ok=O0&O1
    assert np.all(bt[k[ok,-1]]==anchor[ok]-tr.H1)
    assert np.all((bt[k[ok]]%tr.DAY)==23*tr.H1)
    for j0 in np.flatnonzero(ok)[::39]:
        end=np.searchsorted(bt,anchor[j0],side='left')
        assert np.all(k[j0]<end)
        np.testing.assert_equal(bx[:end][k[j0]],bx[k[j0]])
    def f0(Z):
        r=np.diff(Z,axis=1);return np.c_[r[:,-1],r.sum(1),np.abs(r).sum(1)]
    a=Nv[j];b=bx[k]
    P0,E0=[f0(a[:,1:,i]) for i in range(2)]
    P1,E1=[f0(b[:,:,i]) for i in range(2)]
    P2,E2=[f0(a[:,:-1,i]) for i in range(2)]
    F=dict(btc=P0,marginal=np.c_[P0,E0],btc_buffer=P1,buffer=np.c_[P1,E1],btc_day_lag=P2,day_lag=np.c_[P2,E2])
'''+s[b:]
s=s.replace("for yr in (2020,2021):\n        lo,hi=[int(np.datetime64(str(v),'s').astype(int)) for v in (yr,yr+1)]",
"""for yr,lo0,hi0 in (('2020H2','2020-07-01','2021-01-01'),('2021','2021-01-01','2022-01-01')):
        lo,hi=[int(np.datetime64(v,'s').astype(int)) for v in (lo0,hi0)]""")
needle='w=q.copy();w[ev]=tr.fit(f,q,y,train,ev);P[name]=w'
assert s.count(needle)==1
s=s.replace(needle,'''f0=f[train];z=(f-f0.mean(0))/np.maximum(f0.std(0),1e-9)
            np.testing.assert_allclose(z[train].mean(0),0,atol=1e-8)
            w=q.copy();w[ev]=tr.fit(z,q,y,train,ev);P[name]=w''')
s=s.replace("ci_rolled=ci(h,H['rolled'])","ci_nominal=ci(h,H['marginal']),ci_buffer_btc=ci(h,H['btc_buffer']),ci_lag=ci(h,H['day_lag'])")
a=s.index('crossed=int(');b=s.index('scores=scr)',a)
s=s[:a]+"active_nominal=int(sum(m&O0)),active_buffer=int(sum(m&O1)),"+s[b:]
s=s.replace('baseline_pin=REF,results=R','baseline_pin=REF,results=R')
exec(compile(s,str(src),'exec'))
