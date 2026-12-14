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
Q=run(args[7],[args[2],args[5],args[6],args[4]],[("out={}","out={}; stash={}"),(" out[name]={'train':int(sum(tr))}"," stash[name]=q['only24'].copy()\n out[name]={'train':int(sum(tr))}"),("print(json.dumps(out))","")],"")
assert np.array_equal(Q['o'],o) and np.array_equal(Q['B'],b)
M&=np.isin(np.arange(len(o)),Q['I']); E=M&(b!=y)
w=np.where(y,.5/sum(M&y),.5/sum(M&~y))
basefix=E&((P['stash']['near','BIT']!=b)|(S['stash']['long']!=b))
r=M&(Q['stash']['long']!=b)
em=np.zeros(len(o),bool);em[Q['I']]=Q['X'][:,0,0]!=0;em&=M
assert np.all(~r|em)
added=E&~basefix&r
rng=np.random.default_rng(42);out={}
for name,keys in [('month_class',[(months==mm)&(b==cl) for mm in np.unique(months[M]) for cl in (False,True)]),('class',[b==x for x in (False,True)])]:
 sim=np.zeros(2048,dtype=int); active=0
 for k in keys:
  z=k&em; a=int(sum(z&E&~basefix)); c=int(sum(z))-a; d=int(sum(z&r))
  if d:
   active+=d if 0<d<a+c and min(a,c)>0 else 0
   sim+=rng.hypergeometric(a,c,d,2048)
 out[name]=dict(q=np.quantile(sim,[.05,.5,.95]).tolist(),movable_changes=active)
print(json.dumps(dict(n=int(sum(M)),em=int(sum(em)),switches=int(sum(r)),rep=int(sum(E&r)),harm=int(sum(r&~E)),added=int(sum(added)),base_union=int(sum(basefix)),oracle0=100*sum(w*(M&(~E|basefix))),oracle1=100*sum(w*(M&(~E|basefix|added))),null=out)))
