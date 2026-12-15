from pathlib import Path
import sys
import hashlib
import numpy as np
import json
from research.token_grammar.wickchoir import bars
from research.token_grammar import triscope as tr
src,h1,d1,folder,mp,*dirs=map(Path,sys.argv[1:])
pins=['1233dfcca13d6bb5d095af7e965a5d9b1898b3e5810532196b5ddae719ec1520',
      '12a7d0e7a69b1136e3d222587f230609944e95fe8a98060f97383fb2edbae9fa',
      '56d9d3b1737215f7c10b601754f1ee50fe23aca6e2d235bf551b93083a6f0751',
      'c4a4fd3a75f3fba36751b1b131e1627792dd9a9f574a46934a73abc2bb104cb5']
assert [hashlib.sha256(z.read_bytes()).hexdigest() for z in (src,h1,d1,mp)]==pins
t0=d1.read_text();i=t0.index('EPINS=');j=t0.index('k=h1.read_text()',i);exec(compile(t0[i:j],str(d1),'exec'))
t0=h1.read_text();i=t0.index('def archive():');j=t0.index('def feat(',i);exec(compile(t0[i:j],str(h1),'exec'))
s=src.read_text()
a=s.index('    a=np.ones');b=s.index('    f=Path',a)
s=s[:a]+s[b:]
a=s.index('    anchor=t-tr.DAY');b=s.index('    R={}',a)
s=s[:a]+'''    anchor=t-tr.DAY
    dt,dx=bars(s,x,tr.DAY,tr.H1);B=dict(zip(dt,dx[:,3]));E=loadeth()
    bt,bx,bad=archive();T=bt[bt%tr.DAY==0]
    need=T[:,None]+tr.H1*np.arange(-23,1)
    k=np.minimum(np.searchsorted(bt,need),len(bt)-1)
    full=np.all(bt[k]==need,axis=1)
    Z={t:a for t,a in zip(T[full],bx[k[full,-1]])}
    ts=np.array(sorted(set(B)&set(E)&set(Z)))
    V=np.asarray([np.r_[np.log([B[k],E[k]]),Z[k]] for k in ts])
    needed=anchor[:,None]+tr.DAY*np.arange(-24,1)
    j=np.minimum(np.searchsorted(ts,needed),len(ts)-1)
    ok=np.all(needed==ts[j],axis=1)
    a=V[j]
    for k in np.flatnonzero(ok)[::39]:
        e=np.searchsorted(ts,anchor[k],side='right')
        assert np.all(j[k]<e) and ts[j[k,-1]]==anchor[k]
        np.testing.assert_equal(a[k],V[:e][j[k]])
        assert not np.array_equal(ts[np.minimum(j[k],e-2)],needed[k])
    def feat(x):
        r=np.diff(x,axis=1);return np.c_[r[:,-1],r.sum(1),np.abs(r).sum(1)]
    b,e,b1,e1=[feat(a[:,:,i]) for i in range(4)]
    proxy=feat(a[:,:,3]-a[:,:,2]+a[:,:,0])
    F=dict(btc_bit=b,bit_marginal=np.c_[b,e],btc_bin=b1,bin_marginal=np.c_[b1,e1],proxy=np.c_[b,proxy])
'''+s[b:]
s=s.replace("for yr in (2020,2021):\n        lo,hi=[int(np.datetime64(str(v),'s').astype(int)) for v in (yr,yr+1)]",
"""for yr,lo0,hi0 in (('2020H2','2020-07-01','2021-01-01'),('2021','2021-01-01','2022-01-01')):
        lo,hi=[int(np.datetime64(v,'s').astype(int)) for v in (lo0,hi0)]""")
needle='w=q.copy();w[ev]=tr.fit(f,q,y,train,ev);P[name]=w'
assert s.count(needle)==1
s=s.replace(needle,'''f0=f[train];z=(f-f0.mean(0))/np.maximum(f0.std(0),1e-9)
            np.testing.assert_allclose(z[train].mean(0),0,atol=1e-8)
            w=q.copy();w[ev]=tr.fit(z,q,y,train,ev);P[name]=w''')
s=s.replace("ci_rolled=ci(h,H['rolled'])","ci_bit_btc=ci(h,H['btc_bit']),ci_bin_btc=ci(h,H['btc_bin']),ci_bit=ci(h,H['bit_marginal'])")
a=s.index('crossed=int(');b=s.index('scores=scr)',a)
s=s[:a]+s[b:]
s=s.replace('baseline_pin=REF,results=R','baseline_pin=REF,eth=EPINS,matched_days=len(ts),results=R')
exec(compile(s,str(src),'exec'))
