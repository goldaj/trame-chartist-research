from itertools import product
from collections import Counter
import json

def rule(w):
    a,b,q=w[:3],w[3:6],w[6:]
    d=[(abs(u-v),abs(u-z)) for u,v,z in zip(q,a,b)]
    prev=sum(x-y for x,y in d[:2])*sum(x*x-y*y for x,y in d[:2])
    l1=sum(x-y for x,y in d); l2=sum(x*x-y*y for x,y in d)
    return l1*l2<0,l1*l2<0 and prev>0,l1>0

def run():
    assert rule((0,0,3,2,2,0,0,0,0))==(True,True,False)
    result=Counter()
    for w in product(range(4),repeat=9):
        gap,turn,side=rule(w)
        result["paths"]+=1
        result["baseGap"]+=gap
        result["turn"]+=turn
        if turn:
            result["b" if side else "a"]+=1
            r=w[:3][::-1]+w[3:6][::-1]+w[6:][::-1]
            result["flipReverse"]+=not rule(r)[1]
    result["arms"]=[result.pop("a"),result.pop("b")]
    assert dict(result)=={"paths":262144,"baseGap":5904,"turn":3152,"arms":[1576,1576],"flipReverse":1888}
    return result

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
