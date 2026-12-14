from itertools import product
from collections import Counter
A=(-1,0,1)
def parse(x,policy):
 if len(x)<3:return []
 y=[(3,False,len(set(x[:3])-{0})==2,'seed')]
 pos=3
 while pos<len(x):
  if policy=='clock':r='clock'
  elif policy=='alternate':r='move' if len(y)%2 else 'osc'
  else:r='move' if y[-1][2]!=(policy=='reverse') else 'osc'
  z=x[pos:];d=changes=last=0
  cut=False
  for k,a in enumerate(z,1):
   d+=a
   if a:
    changes+=int(last and a!=last);last=a
   done=(abs(d)>=2 if r=='move' else changes>=2 if r=='osc' else k>=4)
   if done or k>=5:
    y.append((pos+k,not done,len(set(z[:k])-{0})==2,r));pos+=k;cut=True;break
  if not cut:break
 return y
C=Counter(); names=['context','reverse','alternate','clock']
for x in product(A,repeat=9):
 m={n:parse(x,n) for n in names}
 a=m['context']
 C["context_switches"]+=sum(u[3]!=v[3] for u,v in zip(a[1:],a[2:]))
 for name,r in m.items():
  C['tokens_'+name]+=len(r)-1
  C['expired_'+name]+=sum(j[1] for j in r)
  C['different_bound_'+name]+=[j[0] for j in a]!=[j[0] for j in r]
  C['different_routing_same_bounds_'+name]+=([j[0] for j in a]==[j[0] for j in r] and [j[3] for j in a]!=[j[3] for j in r])
  for b in A:
   assert parse(x+(b,),name)[:len(r)]==r
   C['append_checks']+=1
print(dict(C))
