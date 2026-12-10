"""Close when the stream has exhibited the six possible strict symbol orders."""
from itertools import permutations, product, combinations
from collections import Counter
import json

PERMS=tuple(permutations("ABC"))
PERMSET=set(PERMS)

def scan(seq):
    pos=[0]*6
    for i,c in enumerate(seq,1):
        for j,p in enumerate(PERMS):
            if pos[j]<3 and p[pos[j]]==c:
                pos[j]+=1
        if sum(pos)==18:
            return i
    return 0

def clocks(seq):
    count=Counter(); pool=set(); laps=0; a=b=0
    for k,s in enumerate(seq,1):
        count[s]+=1;pool.add(s)
        if len(pool)==3:
            pool.clear();laps+=1
        if laps>=2 and not a:a=k
        if min(count.values())>=2 and len(count)==3 and not b:b=k
    return a,b

def main():
    pos="ABACABA";neg="ABCABC"
    assert scan(pos)==7 and clocks(pos)==(0,0)
    assert scan(neg)==0 and clocks(neg)==(6,6)
    for k in range(9):
        for w in product("ABC",repeat=k):
            oracle=PERMSET.issubset(set(combinations(w,3)))
            assert bool(scan(w))==oracle
    count=Counter(); buckets={}; witness=None
    for tup in product("ABC",repeat=10):
        w=''.join(tup)
        s=scan(w);a,b=clocks(w)
        count["all"]+=1
        count["actual_close"]+=s>0
        count["two_covers"]+=a>0
        count["two_counts"]+=b>0
        count["actual_without_two_covers"]+=s>0 and a==0
        count["two_covers_without_actual"]+=a>0 and s==0
        count[f"duration_{s}"]+=1
        key=(tuple(sorted(w)),w[0],w[-1])
        old=buckets.setdefault(key,(w,s))
        if witness is None and bool(old[1])!=bool(s):
            witness=[old,[w,s]]
    assert witness
    for w in (pos,neg,*[v[0] for v in witness]):
        for p in PERMS:
            assert scan(w.translate(str.maketrans("ABC","".join(p))))==scan(w)
        k=scan(w)
        if k:
            for seq in product("ABC",repeat=10-k):
                assert scan(w[:k]+''.join(seq))==k
    print(json.dumps(dict(metrics=count,witness=witness),indent=2,sort_keys=True))

if __name__=="__main__":
    main()
