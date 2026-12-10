"""Stop a FORMCUBE fragment when no continuation is still legal."""
from collections import Counter
from itertools import product
from fractions import Fraction
import json
from research.trame_parallel.gram_formcube import stop
from research.trame_parallel.gram_formcube_open import build


def terminal(prefix, p9, p12):
    if stop(prefix):
        return "match"
    if not p9[prefix] and not p12[prefix]:
        return "impossible"
    return None


def parse(stream, tables):
    start=0; p=""
    out=[]
    for i,c in enumerate(stream,1):
        p+=c
        w=terminal(p,*tables)
        if w is not None:
            out.append((i,i-start,w))
            start=i; p=""
    return out


def words(tab):
    active=[""];d=Counter();sign=Counter()
    for k in range(1,13):
        new=[]
        for s in active:
            for c in "ABC":
                p=s+c
                w=terminal(p,*tab)
                if w:
                    weight=3**(12-k)
                    d[k,w]+=weight
                    sign[k,w]+=1
                else:
                    new.append(p)
        active=new
    assert not active
    assert sum(d.values())==3**12
    assert sum(Fraction(n,3**k) for (k,_),n in sign.items())==1
    return d,sign


def main():
    tab=build()
    d,counts=words(tab)
    v=[(s,parse(s,tab)) for s in ("AAABBBA","AABBABA")]
    assert v[0][1] and not v[1][1]
    stream="AAAABCBCACABAABBABBABABA"
    f=parse(stream,tab)
    assert f==[(3,3,"impossible"),(12,9,"match"),(24,12,"match")]
    for k in range(len(stream)+1):assert parse(stream[:k],tab)==[x for x in f if x[0]<=k]
    success=sum(v for (k,w),v in d.items() if w=="match")
    assert success==4392
    total=3**12
    old=(1296*9+(total-1296)*12)/total
    new=sum(n*k for (k,w),n in d.items())/total
    print(json.dumps(dict(old_mean=old,new_mean=new,terminal_words=sum(counts.values()),
                          weighted={f"{k}_{w}":n for (k,w),n in d.items()},fixture=v,
                          stream_fixture=f,success=success,windows=total),indent=2))


if __name__=="__main__":
    main()
