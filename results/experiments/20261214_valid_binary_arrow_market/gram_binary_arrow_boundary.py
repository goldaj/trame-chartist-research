from itertools import product
from collections import Counter
import json

def count(w,n):
    return Counter(w[i:i+n] for i in range(len(w)-n+1))
def imbalance(w):
    c=count(w,4)
    return c['0010']-c['0100']
def punctuate(w):
    for i in range(4,len(w)+1):
        a=imbalance(w[:i])
        if abs(a)>=2:return i,1 if a>0 else -1
    return None

def main():
    out=Counter();seen={};sample=None
    for z in product('01',repeat=12):
        w=''.join(z);out['words']+=1
        for n in range(3,13):
            v=w[:n];c=count(v,3)
            assert c['001']-c['100']==int(v[:2]=='00')-int(v[-2:]=='00')
            assert c['110']-c['011']==int(v[:2]=='11')-int(v[-2:]=='11')
            out['prefixes']+=1
        D=imbalance(w);assert D==-imbalance(w[::-1])
        c=count(w,3)
        key=(w[:3],w[-3:],tuple(sorted(c.items())))
        if D:
            pair=seen.get((key,-D))
            if pair and sample is None:sample=dict(words=[pair,w],imbalance=[-D,D],shared_triples=dict(c),ends=[w[:3],w[-3:]])
            seen[(key,D)]=w
        a=punctuate(w);b=punctuate(w[::-1])
        out['cut']+=a is not None
        out['cut_equal_edges']+=a is not None and w[:3]==w[-3:]
        out['both_reverse']+=a is not None and b is not None
        out['reverse_clock_changes']+=a is not None and b is not None and a[0]!=b[0]
    return dict(counts=out,fixture=sample)
if __name__=='__main__':print(json.dumps(main(),indent=2))
