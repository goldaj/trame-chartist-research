"""Simultaneous one-deletion robustness of all six subsequences."""
from itertools import product
from collections import Counter
import json
from research.trame_parallel import gram_perspectrum as ref
from research.trame_parallel.valid_perspectrum_dfa import reachable,minimize,DONE

def examine(word,rows,start,done):
    u=start
    one=set()
    for i,c in enumerate(word,1):
        col=ord(c)-65
        one={rows[p][col] for p in one}|{u}
        u=rows[u][col]
        if one=={done}:return i
    return 0

def oracle(word,early):
    return all(ref.scan(word[:j]+word[j+1:early])>0 for j in range(early))

def main():
    s,e=reachable();q,rows,_=minimize(s,e)
    start,done=q[0],q[s.index(DONE)]
    win=Counter();loss=Counter();groups={};witness=None
    for tup in product("ABC",repeat=10):
        w=''.join(tup)
        a=ref.scan(w)
        b=examine(w,rows,start,done)
        if b:
            assert a and b>=a and oracle(w,b) and not oracle(w,b-1)
            assert all(w.count(c)>=2 for c in "ABC")
            win[b]+=1
        if a:
            assert bool(b)==oracle(w,len(w))
            loss[a]+=not bool(b)
            key=(tuple(sorted(w)),w[0],w[-1])
            saved=groups.setdefault(key,(w,a,b))
            if witness is None and bool(saved[2])!=bool(b):witness=[saved,[w,a,b]]
    assert witness
    print(json.dumps(dict(words=3**10,robust_closure=win,accepted_but_fragile_by_closure=loss,
                          same_histogram_and_endpoints=witness),indent=2,sort_keys=True))

if __name__=="__main__":
    main()
