"""Exact omission certificates: singleton vs neighboring pair."""
from collections import Counter
from itertools import product
import json

def cert(word):
    total=sum(word)
    s=(total>0)-(total<0)
    if not s:return (False,False,False)
    single=all(s*(total-a)>0 for a in word)
    pair=all(s*(total-a-b)>0 for a,b in zip(word,word[1:]))
    pooled=all(s*(total-a-b)>0 for i,a in enumerate(word) for b in word[i+1:])
    assert not pooled or pair
    return single,pair,pooled

def confirm():
    counter=Counter();examples={}
    for word in product(range(-3,4),repeat=5):
        if not sum(word):continue
        one,pair,pooled=cert(word)
        key=f"{int(one)}{int(pair)}{int(pooled)}"
        counter[key]+=1;examples.setdefault(key,word)
        assert cert(tuple(-k for k in word))==(one,pair,pooled)
        assert cert(tuple(reversed(word)))==(one,pair,pooled)
    assert cert((4,-2,3,-2))==(False,True,False)
    assert cert((4,4,-5,3))==(True,False,False)
    assert counter["010"] and counter["100"]
    return dict(words=len(range(-3,4))**5,nonzero=sum(counter.values()),
                order_of_bits=["one","adjacent_pair","any_pair"],counts=counter,fixtures=examples)

if __name__=="__main__":
    print(json.dumps(confirm(),sort_keys=True,indent=2))
