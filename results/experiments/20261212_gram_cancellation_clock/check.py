from collections import Counter, defaultdict
from itertools import product

def expanded(ds):
    return [1 if d > 0 else -1 for d in ds for _ in range(abs(d))]

def parse(ds, balanced):
    u = d = pos = 0
    tokens = []
    for move in ds:
        for _ in range(abs(move)):
            pos += 1
            u += move > 0
            d += move < 0
            if (min(u, d) == 2 if balanced else u+d == 4):
                tokens.append((pos, u-d, u+d))
                u = d = 0
    return tuple(tokens), (u,d)

def positions(t):
    return tuple(x[0] for x in t)

def main():
    stats = Counter()
    groups = defaultdict(Counter)
    first = {}
    example = None
    alphabet = (-2,-1,1,2)
    for ds in product(alphabet,repeat=5):
        a,b = parse(ds,True)[0],parse(ds,False)[0]
        for mode in (False,True):
            t, tail = parse(ds,mode)
            assert (t,tail) == parse(expanded(ds),mode)
            assert parse(tuple(-x for x in ds),mode) == (tuple((p,-s,n) for p,s,n in t),tail[::-1])
        a,b = positions(a),positions(b)
        stats['cases'] += 1
        stats['same_frontiers'] += a == b
        stats['reversal_changes'] += a != positions(parse(ds[::-1], True)[0])
        stats['closed_count_'+str(len(a))] += 1
        key = (sum(ds),sum(map(abs,ds)),len(b))
        groups[key][a] += 1
        if key in first and a != first[key][1] and example is None:
            example = (key,first[key],(ds,a))
        first.setdefault(key,(ds,a))
    stats['groups'] = len(groups)
    stats['ambiguous_groups'] = sum(len(c)>1 for c in groups.values())
    stats['ambiguous_paths'] = sum(sum(c.values()) for c in groups.values() if len(c)>1)
    print(dict(stats))
    print(example)

if __name__ == '__main__':
    main()
