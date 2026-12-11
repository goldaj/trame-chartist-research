"""Independent word-factor enumeration and one-letter persistence check."""
import itertools,json
from functools import lru_cache
from research.trame_parallel.gram_lyndon_clock_desync import first,event,proj

@lru_cache(None)
def proper_first(w):
    # A Lyndon word is lexicographically strictly lower than its nonempty proper suffixes.
    # The longest Lyndon prefix is the first factor of the nonincreasing factorization.
    return max(i for i in range(1,len(w)+1)
        if all(w[:i]<w[j:i] for j in range(1,i)))

def run():
    steps=stable=lost=0
    for n in range(1,13):
        for w in itertools.product(range(2),repeat=n):
            p=proper_first(w);assert p==first(w)
            if p==n:continue
            for z in range(2):
                q=proper_first(w+(z,));steps+=1
                assert q==p or q==n+1
                if q==p:stable+=1
                else:lost+=1
    n=miss=dir_lost=mag_lost=hist_count=0; ex=None; mw={}; hist0=set(); hist1=set()
    for w in itertools.product(range(4),repeat=8):
        a,b=proj(w); out=event(w,loss=True)
        if out[0]:
            n+=1; q,l,r,_=out
            dir_lost+=l==q;mag_lost+=r==q
            if (l==q and not a[q-1]) or (r==q and not b[q-1]):miss+=1
            base=tuple(sorted(w));hist1.add(base)
            if ex is None and base in mw:ex=dict(closure=w,no_closure=mw[base],event=out)
        else:
            base=tuple(sorted(w));mw[base]=w;hist0.add(base)
    print(json.dumps(dict(steps=steps,stable=stable,lost=lost,closures=n,direction_lost=dir_lost,magnitude_lost=mag_lost,losing_bit_not_high=miss,both_closure_values_same_histogram=len(hist0&hist1),contrast=ex),sort_keys=True,indent=2))
if __name__=="__main__":run()
