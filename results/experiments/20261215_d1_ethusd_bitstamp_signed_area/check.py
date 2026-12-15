from pathlib import Path
import sys,hashlib
import numpy as np
import json
from research.token_grammar.wickchoir import bars
src,h1,folder=map(Path,sys.argv[1:4])
pins=['1233dfcca13d6bb5d095af7e965a5d9b1898b3e5810532196b5ddae719ec1520',
      '12a7d0e7a69b1136e3d222587f230609944e95fe8a98060f97383fb2edbae9fa']
assert [hashlib.sha256(z.read_bytes()).hexdigest() for z in (src,h1)]==pins
EPINS={
2018:'2aa1f38e2566710a5e97f59df331fd7b1f00d55f59c422cc933b274abe3261e4',
2019:'f4ada6dd9ca7b847d8b04ce91bb732572aef10b8bd14974fd3264ca7622488f2',
2020:'08e90be96bc438f634979f93f6276078189d080108ab60b11a75519d65cb7014',
2021:'7fd57a7236dda65f3d269c718cccd1158f97e48cf2b05efa5468e3c4aa77460c'}
def loadeth():
    R={}
    for year,sha in EPINS.items():
        p=folder/f'ethusd-{year}.json';a=p.read_bytes()
        assert hashlib.sha256(a).hexdigest()==sha
        D=json.loads(a)['data'];assert D.get('market',D.get('pair'))=='ETH/USD'
        lo,hi=[int(np.datetime64(str(v),'s').astype(int)) for v in (year,year+1)]
        for r in D['ohlc']:
            u=int(r['timestamp']);assert lo<=u<hi and u%86400==0 and u+86400 not in R
            if u+86400<1640995200:
                v=float(r['close']);assert np.isfinite(v) and v>0
                R[u+86400]=v
    return R
k=h1.read_text();i=k.index('def feat(');j=k.index('\ndef main():',i)
exec(compile(k[i:j],str(h1),'exec'))
s=src.read_text()
a=s.index('    a=np.ones');b=s.index('    f=Path',a)
s=s[:a]+s[b:]
a=s.index('    anchor=t-tr.DAY');b=s.index('    R={}',a)
s=s[:a]+'''    anchor=t-tr.DAY
    dt,dx=bars(s,x,tr.DAY,tr.H1);B=dict(zip(dt,dx[:,3]));E=loadeth()
    common=sorted(set(B)&set(E));ts=np.array(common)
    A=np.log([[B[a],E[a]] for a in common])
    wanted=anchor[:,None]+tr.DAY*np.arange(-24,1)
    j=np.minimum(np.searchsorted(ts,wanted),len(ts)-1)
    ok=(ts[j]==wanted).all(1);J=A[j]
    for k in np.flatnonzero(ok)[::37]:
        e=np.searchsorted(ts,anchor[k],side='right')
        assert np.all(j[k]<e) and ts[j[k,-1]]==anchor[k]
        np.testing.assert_equal(J[k],A[:e][j[k]])
        assert not np.array_equal(ts[np.minimum(j[k],e-2)],wanted[k])
    F=feat(J)
'''+s[b:]
needle='w=q.copy();w[ev]=tr.fit(f,q,y,train,ev);P[name]=w'
assert s.count(needle)==1
s=s.replace(needle,'''f0=f[train];z=(f-f0.mean(0))/np.maximum(f0.std(0),1e-9)
            np.testing.assert_allclose(z[train].mean(0),0,atol=1e-8)
            w=q.copy();w[ev]=tr.fit(z,q,y,train,ev);P[name]=w''')
s=s.replace("ci_rolled=ci(h,H['rolled'])","ci_shift=ci(h,H['shift']),ci_unsigned=ci(h,H['unsigned'])")
a=s.index('crossed=int(');b=s.index('scores=scr)',a)
s=s[:a]+'''different=int(sum(np.any(abs(F['oriented'][ev,7:]-F['shift'][ev,7:])>1e-12,axis=1))),'''+s[b:]
s=s.replace('baseline_pin=REF,results=R','baseline_pin=REF,eth=EPINS,results=R')
exec(compile(s,str(src),'exec'))
