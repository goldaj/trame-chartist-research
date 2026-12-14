from itertools import product, permutations, combinations_with_replacement
from collections import Counter
import json

opts=list(combinations_with_replacement((-1,0,1),3))
P={x:set(permutations(x)) for x in opts}
def nextstate(S,w):
    n=w.count(1)
    if -1 in w:return set(range(min(2,n)+1))
    return {min(2,s+n) for s in S}
def apply(s,w):
    for x in w:
        if x<0:s=0
        elif x>0:s=min(2,s+1)
    return s
def main():
    c=Counter();fixture=None
    for blocks in product(opts,repeat=3):
        states={0};unsafe=0
        for w in blocks:
            present={apply(st,u) for st in states for u in P[w]}
            assert nextstate(states,w)==present
            states=present;unsafe=apply(unsafe,w)
            c["checkpoints"]+=1
            c["cert_candidate"]+=states=={2}
            c["uncertain_action"]+=2 in states and len(states)>1
            c["naive_uncertified"]+=unsafe==2 and states!={2}
            if states!={2} and unsafe==2 and fixture is None:fixture=dict(blocks=blocks,states=sorted(states))
    print(json.dumps(dict(metrics=c,example=fixture),indent=2))
if __name__=="__main__":main()
