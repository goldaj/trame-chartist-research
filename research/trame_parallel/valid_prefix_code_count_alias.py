from itertools import product
from research.trame_parallel.gram_prefix_code_tie_break import cut

def simple(w):
    if len(w)<7:
        return 0,0,0
    count=[w[:6].count(k) for k in range(4)]
    return (7,3,1) if sorted(count)==[1,1,2,2] and count[w[6]]==2 else (0,0,0)

def run():
    n=0
    for w in product(range(4),repeat=8):
        a,b=cut(w),simple(w)
        assert a==b
        n+=a[0]>0
    assert n==8640
    return n

if __name__=="__main__":
    print(run())
