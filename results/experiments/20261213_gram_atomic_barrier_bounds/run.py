from itertools import product
from collections import defaultdict, Counter
out=Counter()
for b in (2,3,4):
    for start in range(1-b,b):
        for m in range(9):
            bins=defaultdict(set)
            for w in product((-1,1), repeat=m):
                x=start
                hit=0
                for a in w:
                    x+=a
                    if abs(x)>=b:
                        hit=1 if x>0 else -1
                        break
                bins[w.count(1)].add(hit)
                out['words']+=1
            for pp in range(m+1):
                nn=m-pp
                got=set()
                if start+pp>=b:got.add(1)
                if start-nn<=-b:got.add(-1)
                if abs(start+pp-nn)<b:got.add(0)
                assert got==bins[pp]
                out.update(cells=1,open_and_both=len(got)==3,closed_ambiguous_side=got=={-1,1})
print(dict(out))
