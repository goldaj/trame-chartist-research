from pathlib import Path
from hashlib import sha1
import sys
p=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()=="9d2242f189c0527046d67651878e65f2e3f575ba"
code=p.decode()
start=code.rindex("for year in (2020,2021):")
code=code[:start]+'''from collections import deque
def replay(key,wrong,t,h):
 Q=[deque(maxlen=15) for _ in range(8)]
 flip=np.zeros(len(t),bool); seen=np.zeros(len(t),int); ptr=0
 for j,k in enumerate(key):
  while ptr<j and t[ptr]<=t[j]-h:
   if key[ptr]:Q[key[ptr]].append(int(wrong[ptr]))
   ptr+=1
  if not k:continue
  n=len(Q[k]);seen[j]=n;flip[j]=n>=7 and 2*sum(Q[k])>n
 return flip,seen
ep=lambda s:int(np.datetime64(s,'s').astype('int64'))
select=(t>=ep("2020-01-01"))&(t<ep("2022-01-01"))
tt=t[select]; yy=y[select]; ref=p[select]>th[select]
P=np.stack([q[select]>th[select] for q in (r["count"],a["fixed_slots"],a["warp"])],axis=1)
A=P!=ref[:,None]; key=A.astype(int)@np.array([1,2,4]);wrong=ref!=yy
flip,n=replay(key,wrong,tt,86400)
alt=wrong.copy();j=len(tt)//2;alt[j]=~alt[j]
np.testing.assert_equal(flip[:j+1],replay(key,alt,tt,86400)[0][:j+1])
for year in (2020,2021):
 sel=(tt>=ep(f"{year}-01-01"))&(tt<ep(f"{year+1}-01-01"))
 z=yy[sel]; base=~wrong[sel]; k=key[sel]; q=flip[sel]; g=np.array([.5/z.sum() if v else .5/(~z).sum() for v in z])
 d=np.where(base,-1,1)*g
 optimal=[i for i in range(1,8) if d[k==i].sum()>0]
 ba=lambda f:100*float(g[f].sum())
 result[year]=dict(n=int(sel.sum()),cut=ba(base),oracle=ba(base|(k>0)),oracle_mask=ba(base^np.isin(k,optimal)),
  majority=ba(base^(A[sel].sum(1)>=2)),prequential=ba(base^q),unseen_gate=int(((k>0)&(n[sel]<7)).sum()),
  prequential_repairs=int((q&~base).sum()),prequential_harms=int((q&base).sum()),
  optimal_mask=optimal,local_masks={str(i):100*float(d[k==i].sum()) for i in range(1,8)})
print(json.dumps(result,indent=2))
'''
exec(compile(code,"<pinned_exact_D1_overlap>","exec"),{"__name__":"__main__"})
