from itertools import product
from collections import Counter
AL=(-1,0,1)
def step(st,x,i):
    a=set()
    for pos,val in st:
        if pos:
            a.add((pos,val));continue
        for z in (AL if x is None else (x,)):
            k=val+z
            a.add((i,k//2) if abs(k)==2 else (0,k))
    return frozenset(a)
def hit(w):
    s=0
    for i,k in enumerate(w,1):
        s+=k
        if abs(s)==2:return (i,s//2)
    return (0,s)
def main():
    stats=Counter()
    for w in product((*AL,None),repeat=7):
        a=frozenset({(0,0)});certified=None
        for i,k in enumerate(w,1):
            a=step(a,k,i)
            if certified:assert a==certified
            if len(a)==1 and next(iter(a))[0]:certified=a
        assert a=={hit(w0) for w0 in product(*(AL if v is None else (v,) for v in w))}
        labels={s if p else 0 for p,s in a}
        zero=hit(tuple(0 if k is None else k for k in w))
        assert zero in a
        if labels=={0}:c='open'
        elif 0 in labels:c='mixed_status'
        elif len(labels)==2:c='signed_ambiguous'
        elif len(a)==1:c='exact_time_sign'
        else:c='exact_sign_only'
        stats[c]+=1
        stats['false_label_from_zero']+=len(labels)>1
        stats['unsupported_exact_event_from_zero']+=bool(zero[0]) and len(a)>1
        stats['unsupported_time_from_zero']+=bool(zero[0]) and len({p for p,s in a})>1
        if None in w:stats['unknown']+=1
    print(dict(stats))
if __name__=='__main__':main()
