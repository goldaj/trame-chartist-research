from dataclasses import dataclass
from itertools import product
from fractions import Fraction
@dataclass(frozen=True)
class Bar:
    start:int
    end:int
    admitted:int
    label:int
def encode(a,b,o):
    assert a.start<a.end<=a.admitted and b.start<b.end<=b.admitted
    if max(a.admitted,b.admitted)>o:return None
    h=max(0,min(a.end,b.end)-max(a.start,b.start))
    da=a.end-a.start;db=b.end-b.start
    status='aligned' if h==da==db else 'partial' if h else 'disjoint'
    return status,h,da-h,db-h,Fraction(h,da+db-h),o-a.admitted,o-b.admitted
def run():
    from collections import Counter
    counts=Counter()
    for gap in range(-30,31):
        a,b=Bar(0,24,25,11),Bar(gap,gap+24,gap+25,11)
        o=max(a.admitted,b.admitted)
        r=encode(a,b,o)
        counts[r[0]]+=1
        assert r[1]==len(set(range(a.start,a.end))&set(range(b.start,b.end)))
        assert (r[1]+r[2],r[1]+r[3])==(24,24)
        assert encode(b,a,o)[:5]==r[:5]
        assert encode(a,b,o-1) is None
    for a_len,b_len in product((4,7,24),repeat=2):
        a,b=Bar(12,12+a_len,13+a_len,11),Bar(12,12+b_len,13+b_len,11)
        r=encode(a,b,24+max(a_len,b_len))
        assert r[1]==min(a_len,b_len)
        assert (r[0]=='aligned')==(a_len==b_len)
    a=Bar(0,24,25,11);b=Bar(30,54,55,11)
    assert a.label==b.label and encode(a,b,55)[0]=='disjoint'
    print('same-label fixtures',dict(counts))
if __name__=='__main__':run()
