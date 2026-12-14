from itertools import product
from collections import Counter,defaultdict
import json

def parse(x,mode):
 s=0;direction=0;record=0;start=None;out=[]
 for i,a in enumerate(x):
  s+=a
  if not direction:
   if abs(s)>=2:
    direction=1 if s>0 else -1;record=abs(s);start=i
   continue
  v=s*direction;record=max(record,v)
  stop=(record-v>=2 and v<=0) if mode=='hyst' else (record-v>=2) if mode=='drop' else v<=1
  if stop:
   out.append((start,i,direction));direction=0;s=0
 return out
C=Counter();L=defaultdict(Counter);B=defaultdict(set)
for x in product((-1,0,1),repeat=7):
 C['words']+=1
 R={a:parse(x,a) for a in ('hyst','drop','return')}
 for i in range(8):
  assert parse(x[:i],'hyst')==[z for z in R['hyst'] if z[1]<i]
  C['prefix_checks']+=1
 for a,v in R.items():
  C[a+'_words_with_closure']+=bool(v)
  for start,end,_ in v:L[a][end-start]+=1
 B[tuple(sorted(x))].add(len(R['hyst']))
 C['same_as_drop']+=R['hyst']==R['drop']
 C['same_as_return']+=R['hyst']==R['return']
print(json.dumps(dict(metrics=C,durations=L,histogram_collisions=sum(len(v)>1 for v in B.values()))))
