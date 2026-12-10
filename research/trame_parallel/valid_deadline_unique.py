"""Unique perfect matching iff its contracted graph has no alternating cycle."""
from itertools import product
import json
from collections import Counter
import random

def edges(w):
    left=tuple(i for i,x in enumerate(w) if x<3)
    right=tuple(i for i,x in enumerate(w) if x>=3)
    adj={i:tuple(j for j in right if abs(i-j)<=3 and abs(w[i]%3-w[j]%3)<=1) for i in left}
    return left,right,adj

def classify(w):
    left,right,adj=edges(w)
    if len(left)!=len(right):return 0
    chosen={}
    def add(i,seen):
        for j in adj[i]:
            if j in seen:continue
            seen.add(j)
            if j not in chosen or add(chosen[j],seen):
                chosen[j]=i
                return True
        return False
    if not all(add(i,set()) for i in left):return 0
    state={}
    def cycling(i):
        if i in state:return state[i]==1
        state[i]=1
        for j in adj[i]:
            k=chosen[j]
            if k!=i and cycling(k):return True
        state[i]=2
        return False
    return 2 if any(cycling(i) for i in left) else 1

def exact(w):
    if not w:return 1
    n=0
    for j in range(1,len(w)):
        valid=(w[0][1]//3!=w[j][1]//3 and abs(w[0][0]-w[j][0])<=3 and abs(w[0][1]%3-w[j][1]%3)<=1)
        if valid:n+=exact(w[1:j]+w[j+1:])
        if n>=2:return 2
    return n

def audit():
    c=Counter();r=random.Random(20261210)
    for n,words in ((6,product(range(6),repeat=6)),(12,(tuple(r.randrange(6) for _ in range(12)) for i in range(2500)))):
        for w in words:
            a=classify(w)
            assert a==exact(tuple(enumerate(w)))
            assert a==classify(tuple(x^0 for x in w[::-1]))
            c[(n,a)]+=1
    assert classify((0,0,3,4,3,0,2,3))==1
    return {str(n):{str(k):c[n,k] for k in range(3)} for n in (6,12)}
if __name__=="__main__": print(json.dumps(audit(),sort_keys=True,indent=2))
