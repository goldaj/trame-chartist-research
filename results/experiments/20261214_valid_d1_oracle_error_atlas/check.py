import hashlib,sys,json
from pathlib import Path
import numpy as np
def replay(f,pin,args):
 data=Path(f).read_bytes();assert hashlib.sha256(data).hexdigest()==pin
 sys.argv=[f,*args]
 env={'print':lambda *_:None}
 exec(compile(data,f,'exec'),env)
 return env
p,w,t,ke,bs,kb,bt,be,te,gd,ex,tree=sys.argv[1:]
P=replay(p,'e5cdc2483b80350e8bee0a5b075ae49401f9da55e43364356377484dfe3cd9b7',[ke,bs,t,kb])
W=replay(w,'508e953e1cbce6bf9879e47ab1844ec0e06b18ec51f34ebd06226e08630b1291',[t,bt,be,te,gd,ex])
o,y,b=P['O'],P['y'],P['b']
assert np.array_equal(o,W['O']) and np.array_equal(y,W['y']) and np.array_equal(b,W['cut'])
m=(o>=1609459200)&np.isin(np.arange(len(o)),np.intersect1d(P['I'],W['I']))
e=m&(y!=b)
weights=np.where(y,.5/sum(m&y),.5/sum(m&~y))*100
p_union=np.any([P['zk'][x]!=b for x in [('long','BIT'),('long','KRA'),('near','BIT')]],axis=0)&m
s=m&(W['pred']['joint']!=b)
src=Path(tree).read_bytes()
assert hashlib.sha256(src).hexdigest()=='84505e552843af5fb0db2d110ae73c2aa65ad7d7138a223ce39996be415765bf'
src=src.decode();needle=" out[name]={'train':int(sum(tr))}"
assert src.count(needle)==1
src=src.replace(needle," stash[name]=q.copy()\n"+needle)
sys.argv=[tree,kb,t];T={'stash':{},'print':lambda *_:None}
exec(compile(src,tree,'exec'),T)
assert np.array_equal(o,T['o']) and np.array_equal(y,T['y']) and np.array_equal(b,T['B'])
assert np.isin(np.flatnonzero(m),T['I']).all()
old=p_union|s
a=m&(T['stash']['long']['position']!=b)
from itertools import combinations
flags=np.stack([m&(P['zk'][x]!=b) for x in [('long','BIT'),('long','KRA'),('near','BIT')]]+[s,a])
winners=e & flags.any(0)
remaining=e&~winners
cells={}; unrep={}
mo=o.astype('datetime64[s]').astype('datetime64[M]').astype(int)%12
for qi in range(4):
 z=m&(mo//3==qi)
 unrep[qi+1]=[int(sum(z&remaining&(y==c))) for c in (0,1)]
b0=float(weights[m&~e].sum())
for k in range(1,6):
 for ids in combinations(range(5),k):
  v=e&flags[list(ids)].any(0)
  cells[','.join(map(str,ids))]=[int(sum(v)),b0+float(weights[v].sum())]
out=dict(n=int(sum(m)),labels=[int(sum(m&(y==j))) for j in (0,1)],unrepairable=unrep,losses=[int(sum(remaining&(y==c))) for c in (0,1)],exclusive=[int(sum(e&f&(flags.sum(0)==1))) for f in flags],coalitions=cells,constant=[len(np.unique((b^f)[m]))==1 for f in flags],opposite_pairs=[(i,j) for i,j in combinations(range(5),2) if np.all(flags[i][m]!=flags[j][m])])
print(json.dumps(out))

