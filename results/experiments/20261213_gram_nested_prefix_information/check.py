from itertools import product
from collections import Counter

def words(n):
    return list(product((0,1), repeat=n))

def decision(p):
    low=sum(p)
    high=low+6-len(p)
    return 1 if low>=4 else 0 if high<4 else None

def main():
    prefixes=[p for n in range(7) for p in words(n)]
    for p in prefixes:
        observed={int(sum(p+s)>=4) for s in words(6-len(p))}
        expected=next(iter(observed)) if len(observed)==1 else None
        assert decision(p)==expected
    w=words(6)
    clocks=Counter(next(i for i in range(1,7) if decision(x[:i]) is not None) for x in w)
    pseudo={p:len({int(sum(p+s)>=4) for s in words(3)}) for p in words(3)}
    assert all(decision(x)==int(sum(x)>=4) for x in w)
    assert sum(clocks.values())==64 and clocks[6]==20
    print(len(prefixes), dict(sorted(clocks.items())), sum(v>1 for v in pseudo.values()))

if __name__=="__main__":
    main()
