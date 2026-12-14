import sys,json,hashlib
from pathlib import Path
src,*args=sys.argv[1:]
data=Path(src).read_bytes()
assert hashlib.sha256(data).hexdigest()=='ba18be99652ccf633f8788cf48cd11b863c9fba7d7f6c46739b6f9f2619a92db'
sys.argv=[src,*args]
needle=b'M=Path(m2).read_bytes()'
assert data.count(needle)==1
exec(compile(data.split(needle)[0],src,'exec'))
A=np.stack([m&(P['zk'][x]!=b) for x in [('long','BIT'),('long','KRA'),('near','BIT')]]+[m&(W['pred']['joint']!=b),m&(T['stash']['long']['position']!=b),m&(D['stash']['long']['dislocation']!=b),f,m&(new!=b)])
labels=['BIT_long','KRA_long','BIT_near','WORLD','position','dislocation','FIFO','ADS']
from itertools import combinations
s1=m&(o<1625097600);s2=m&(o>=1625097600)
def weight(s):return np.where(y,50/sum(s&y),50/sum(s&~y))*s
w1,w2=map(weight,(s1,s2))
b1=w1[~e].sum(); b2=w2[~e].sum()
def gain(U,w):return float(w[U&e].sum())
out={}
for n in range(1,len(A)+1):
 pairs=[]
 for inds in combinations(range(len(A)),n):
  u=A[list(inds)].any(0)
  assert np.all(u<=A.any(0))
  pairs.append((gain(u,w1),gain(u,w2),inds))
 p=sorted(pairs,key=lambda p:(-p[0],p[2]))[0]
 max2=max(x[1] for x in pairs)
 out[n]=dict(n_coalitions=len(pairs),selected=[labels[i] for i in p[2]],s1_ceiling=b1+p[0],s2_transfer=b2+p[1],s2_hindsight=b2+max2,s2_median=b2+np.median([x[1] for x in pairs]),s2_repair_mass_captured=p[1]/gain(A.any(0),w2))
def details(s,w,b0):
 flip=(A.sum(0)>len(A)/2)&s
 return dict(n=int(s.sum()),base=b0,majority=b0+float(w[flip&e].sum()-w[flip&~e].sum()),repairable=int(sum(s&e&A.any(0))),exclusive={k:int(sum(s&e&A[j]&(A.sum(0)==1))) for j,k in enumerate(labels)})
assert not np.any(s1&s2)
print(json.dumps(dict(s1=details(s1,w1,b1),s2=details(s2,w2,b2),out=out)))
