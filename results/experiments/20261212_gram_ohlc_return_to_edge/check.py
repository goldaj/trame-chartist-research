from itertools import product

def word(o,h,l,c):
    if not l<=min(o,c)<=max(o,c)<=h:
        raise ValueError("invalid OHLC")
    if h==l:return "flat"
    first="L" if o==l else "H" if o==h else "?"
    last="L" if c==l else "H" if c==h else "?"
    return first+last

def subs(seq,motif):
    it=iter(seq)
    return all(any(x==y for x in it) for y in motif)

if __name__=="__main__":
    witness={}
    for n in range(2,7):
        for p in product(range(3),repeat=n):
            o,c=p[0],p[-1]; h=max(p);l=min(p);key=(o,h,l,c)
            w=word(*key)
            witness.setdefault(key,set()).add(w)
            if w=="LL": assert subs(p,(l,h,l))
            if w=="HH": assert subs(p,(h,l,h))
            if w=="LH": assert subs(p,(l,h))
            if w=="HL": assert subs(p,(h,l))
            assert word(*(2*x+1 for x in key))==w
    L=(0,2,0,0);H=(2,2,0,2)
    assert L[-1]-L[0]==H[-1]-H[0]==0
    assert word(*L)=="LL" and word(*H)=="HH"
    assert word(0,2,0,2)=="LH"  # also consistent with 0,2,0,2 or 0,2
    try:word(0,2,1,1)
    except ValueError:pass
    else: raise AssertionError("invalid OHLC accepted")
    print("verified candidate paths:",sum(3**n for n in range(2,7)), "distinct OHLC:",len(witness))
