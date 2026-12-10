"""Enumerate hypothetical completions of an observed FORMCUBE prefix."""
from itertools import product, permutations
from collections import Counter
import json
from research.trame_parallel.gram_formcube import stop


def build():
    p9=Counter(); p12=Counter()
    for seq in product("ABC",repeat=12):
        s=''.join(seq);k=stop(s)
        if k:
            dest=p9 if k==9 else p12
            dest[s]+=1
    for dest in (p9,p12):
        for size in range(11,-1,-1):
            for seq in product("ABC",repeat=size):
                s=''.join(seq)
                total=sum(dest[s+x] for x in "ABC")
                if total:
                    dest[s]=total
    return p9,p12


def main():
    a,b=build()
    assert a['']==1296 and b['']==3096
    witnesses={}
    out={}
    found=None
    for k in range(13):
        closed,live,dead=0,0,0
        for seq in product("ABC",repeat=k):
            s=''.join(seq)
            stop_at=stop(s)
            if stop_at:
                closed+=1
                assert (a[s],b[s])==((3**(12-k),0) if stop_at==9 else (0,1))
                continue
            if a[s]+b[s]:
                live+=1
            else:
                dead+=1
            if k<12:
                assert a[s]==sum(a[s+c] for c in "ABC")
                assert b[s]==sum(b[s+c] for c in "ABC")
            if k==7:
                sig=(a[s],b[s])
                key=(tuple(sorted(s)),s[0],s[-1])
                old=witnesses.setdefault(key,(s,sig))
                if old[1]!=sig and found is None:
                    found=[old,[s,sig]]
        out[k]=dict(closed=closed,open_extendable=live,open_dead=dead)
    assert found
    for s,sig in found:
        for p in permutations("ABC"):
            z=s.translate(str.maketrans("ABC","".join(p)))
            assert (a[z],b[z])==sig
    print(json.dumps(dict(prefix_lengths=out,same_content_witness=found,root=[a[''],b['']]),
                     indent=2))


if __name__=="__main__":
    main()
