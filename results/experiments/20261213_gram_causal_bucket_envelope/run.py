from itertools import product
from functools import lru_cache
import json

alphabet=tuple(product((-1,0,1), repeat=2))
def det(a,b): return a[0]*b[1]-a[1]*b[0]
def sgn(v): return int(v>0)-int(v<0)

@lru_cache(None)
def state(w):
    a=b=g=h=j=0
    for x,y in w:
        g+=a*y-b*x
        h+=abs(x*y)
        j+=x*y
        a+=x;b+=y
    # Independent reference: explicitly resolve each atomic bucket,
    # then compute the antisymmetric term over all distinct event pairs.
    opts=[(((x,0),(0,y)),((0,y),(x,0))) if x*y else (((x,y),),) for x,y in w]
    ref=[]
    for blocks in product(*opts):
        v=sum(blocks,())
        ref.append(sum(det(p,q) for i,p in enumerate(v) for q in v[i+1:]))
    assert min(ref)==g-h and max(ref)==g+h
    valid=len(w)>=3 and abs(a)<=1 and abs(b)<=1
    sign=sgn(g) if abs(g)>h else 0
    return (sign,sgn(g+j),sgn(g)) if valid else (0,0,0)

@lru_cache(None)
def first(w):
    if not w:return ((0,0),)*3
    return tuple((len(w),v) if not prev[0] and v else prev
                 for prev,v in zip(first(w[:-1]),state(w)))

def main():
    closed=[0,0,0]; differs=[0,0]; examples={}; ex=None; count=0; pref=0
    for k in product(alphabet,repeat=5):
        cut=first(k); count+=1
        for i,c in enumerate(cut):closed[i]+=bool(c[0])
        for i in (1,2):differs[i-1]+=cut[0]!=cut[i]
        swap=first(tuple((b,a) for a,b in k))[0]
        assert swap==(cut[0][0],-cut[0][1])
        for n in range(1,6):
            expected=tuple(c if c[0] and c[0]<=n else (0,0) for c in cut)
            assert first(k[:n])==expected; pref+=1
        # Both words must close at the same time and differ in sign,
        # with identical packet histogram in the emitted prefix itself.
        n,s=cut[0]
        if n and ex is None:
            segment=k[:n]; key=tuple(sorted(segment)); e=examples.get(key)
            if e is not None and e[1]!=s:ex=[e,(segment,s)]
            else:examples[key]=(segment,s)
    assert count==59049 and state.cache_info().currsize==66429
    print(json.dumps(dict(words=count,unique_prefixes=state.cache_info().currsize,prefix_check=pref,
          closed=closed,differs_vs_witness=differs,same_hist_closed_example=ex),indent=2))
if __name__=="__main__":main()
