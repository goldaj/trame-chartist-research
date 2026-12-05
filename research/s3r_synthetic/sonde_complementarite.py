from collections import defaultdict
from random import Random
r=Random(62026)
xs=[]
for i in range(16384):
    a,b=r.randrange(2),r.randrange(2)
    y=int(a==b) ^ int(r.random()<.10)
    xs.append((a,b,y))
for name,key in [('aucun',lambda a,b: ()),('A',lambda a,b:(a,)),('B',lambda a,b:(b,)),('A x 64',lambda a,b:(a,)*64),('A+B',lambda a,b:(a,b))]:
    d=defaultdict(lambda:[1,2])
    for a,b,y in xs[:8192]:
        v=d[key(a,b)];v[0]+=y;v[1]+=1
    probs=[d[key(a,b)][0]/d[key(a,b)][1] for a,b,y in xs[8192:]]
    ya=[x[2] for x in xs[8192:]]
    print(name, f'accuracy {100*sum((p>=.5)==y for p,y in zip(probs,ya))/len(ya):.2f}%', f'Brier {sum((p-y)**2 for p,y in zip(probs,ya))/len(ya):.4f}')
