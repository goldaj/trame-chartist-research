from collections import Counter, defaultdict
from itertools import product
import json

def key(a):
    return tuple(sorted(Counter(a).items())),tuple(sorted(Counter(tuple(sorted(e)) for e in zip(a,a[1:])).items()))

def circ(a):
    return sum((b-c)%3==1 for c,b in zip(a,a[1:]))-sum((b-c)%3==2 for c,b in zip(a,a[1:]))

def main():
    pools=defaultdict(list)
    for x in product((-1,0,1),repeat=5):
        a=(0,*x,0);b=a[::-1]
        assert key(a)==key(b) and circ(a)==-circ(b)
        if len(set(a))<3: assert circ(a)==0
        pools[key(a)].append(circ(a))
    a=(0,1,-1,0,1,-1,0);b=a[::-1]
    assert key(a)==key(b) and circ(a)==6 and circ(b)==-6
    m=[v for v in pools.values() if len(set(v))>1]
    j=[v for v in pools.values() if len(set(map(abs,v)))>1]
    print(json.dumps(dict(words=243,classes=len(pools),signed_ambiguous=len(m),signed_ambiguous_words=sum(map(len,m)),absolute_ambiguous=len(j),absolute_ambiguous_words=sum(map(len,j)),counts=Counter(c for v in pools.values() for c in v)),sort_keys=True,indent=2))
if __name__=="__main__":main()
