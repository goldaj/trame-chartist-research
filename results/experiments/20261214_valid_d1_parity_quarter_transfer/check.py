import sys,hashlib,json
from pathlib import Path
import numpy as np
args=sys.argv[1:]
def run(path, argv, substitutions, footer):
    src=Path(path).read_text()
    for a,b in substitutions:
        assert src.count(a)==1
        src=src.replace(a,b)
    sys.argv=[path,*argv]
    g={}
    exec(compile(src+footer,path,'exec'),g)
    return g
P=run(args[0],[args[2],args[3],args[4],args[5]],[("out=dict(train={},test={},pins=PINS)","out=dict(train={},test={},pins=PINS); stash={}"),("  for k,y0 in", "  stash[label,name]=z.copy()\n  for k,y0 in"),("print(json.dumps(out))","")],"")
S=run(args[1],[args[2],args[5],args[6],args[4]],[("out={}","out={}; stash={}"),(" out[name]={'train':int(sum(tr))}"," stash[name]=q['synthetic'].copy()\n out[name]={'train':int(sum(tr))}"),("print(json.dumps(out))","")],"")
assert np.array_equal(P['O'],S['o']) and np.array_equal(P['y'],S['y']) and np.array_equal(P['b'],S['B'])
o,y,b=P['O'],P['y'],P['b']
M=(o>=1609459200)&(o<1640995200)&np.isin(np.arange(len(o)),np.intersect1d(P['I'],S['I']))
E=M&(b!=y)
w=np.where(y,0.5/sum(M&y),0.5/sum(M&~y))
months=P['month']
g=[np.flatnonzero(M&(months==m)&(b==cl)) for m in np.unique(months[M]) for cl in (False,True)]
Q=((months.astype(int)%12)//3)+1
A={'BIT':P['stash']['near','BIT'],'KRA':P['stash']['near','KRA'],'SYN':S['stash']['long']}
def one(W,a):
    sign=y[W];rep=W&(a!=b)&(a==y);harm=W&(a!=b)&(a!=y)
    direction=lambda x:100*float(np.mean([np.mean((x==y)[W&(y==c)]) for c in (0,1)]))
    return dict(n=int(W.sum()),up=int(sum(sign)),rep=int(sum(rep)),harm=int(sum(harm)),gain=direction(a)-direction(b))
R={}
for name,a in A.items():
    R[name]={'total':one(M,a),'quarters':[one(M&(Q==i),a) for i in [1,2,3,4]],'leaveout':[one(M&(Q!=i),a)['gain'] for i in [1,2,3,4]]}
print(json.dumps(R))
