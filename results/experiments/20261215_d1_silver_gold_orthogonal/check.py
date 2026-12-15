from pathlib import Path
import runpy,sys,hashlib
import numpy as np
import json
src,h1,slv,archive,cal=map(Path,sys.argv[1:6])
pins=['1233dfcca13d6bb5d095af7e965a5d9b1898b3e5810532196b5ddae719ec1520',
      '34e594961c58f9adef209147b232eb2e2871a7116d638a37d185cb8e1d986576',
      '185047508ff8b65eb17ef926ffe28bd3d05bc742f1857fc6a4245f722ca49548',
      'b1de4fd7d2b33847157352dac79442b964ef58fdf401436b0dc0da4de564bcc8',
      '54664782832f03ee3e2160f43a8b715742c8da73a7caed407bd4b9c714461d32']
assert [hashlib.sha256(z.read_bytes()).hexdigest() for z in (src,h1,slv,archive,cal)]==pins
read_silver=runpy.run_path(str(slv))['read']
k=h1.read_text();i=k.index('def tokens(');j=k.index('\ndef main():',i)
exec(compile(k[i:j],str(h1),'exec'))
s=src.read_text().replace('np.arange(-47,1)','np.arange(-23,1)',1)
a=s.index('    a=np.ones');b=s.index('    f=Path',a)
s=s[:a]+s[b:]
a=s.index('    X=np.stack');b=s.index('    R={}',a)
s=s[:a]+'''    F,has,ed=tokens(anchor,A[:,:,3])
    ok&=has
    X=F['common']
    F.pop('silver')
    S=F['add'][:,2:5]
    G=F['add'][:,5:8]
'''+s[b:]
e='for name,f in F.items():\n            w=q.copy();w[ev]=tr.fit(f,q,y,train,ev);P[name]=w'
assert s.count(e)==1
s=s.replace(e,'''Sa=S[train];Ga=G[train]
        U=Ga-Ga.mean(0);Z=Sa-Sa.mean(0)
        beta=(Z*U).mean(0)/np.maximum((U*U).mean(0),1e-14)
        z=S-Sa.mean(0)-(G-Ga.mean(0))*beta
        np.testing.assert_allclose((z[train]*U).mean(0),0,atol=1e-12)
        arm={**F,'residual':np.c_[X,z],'gold_residual':np.c_[X,G,z]}
        for name,f in arm.items():
            a=f[train];u=(f-a.mean(0))/np.maximum(a.std(0),1e-9)
            w=q.copy();w[ev]=tr.fit(u,q,y,train,ev);P[name]=w''')
s=s.replace("ci_rolled=ci(h,H['rolled'])","ci_gold=ci(h,H['gold']),ci_add=ci(h,H['add'])")
i=s.index('crossed=int(');j=s.index('scores=scr)',i)
s=s[:i]+"beta=beta.tolist(),source_days=len(np.unique(ed[ev])),"+s[j:]
exec(compile(s,str(src),'exec'))
