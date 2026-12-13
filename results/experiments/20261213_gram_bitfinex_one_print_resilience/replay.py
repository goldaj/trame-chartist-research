from collections import Counter, defaultdict
from decimal import Decimal
from hashlib import sha256
from itertools import product
from pathlib import Path
import json,sys

def sign(x):
    return int(x>0)-int(x<0)

def robust(a):
    s=sum(a)
    if s==0:
        return all(x==0 for x in a)
    return all(sign(s-x)==sign(s) for x in (max(a),min(a)))

def main(root):
    root=Path(root)
    m=json.loads((root/'manifest.json').read_text())
    m=list(m.items())[:48];assert len(m)==48
    n=0
    for k in range(1,7):
        for a in product((-2,-1,1,2),repeat=k):
            assert robust(a)==all(sign(sum(a)-x)==sign(sum(a)) for x in a)
            n+=1
    stats=Counter();years=defaultdict(Counter)
    for k,v in m:
        if not v['valid']:continue
        buf=(root/(k+'.json')).read_bytes();assert sha256(buf).hexdigest()==v['sha256']
        A=json.loads(buf,parse_float=Decimal)
        assert len(A)==v['rows'] and all(row[2] for row in A)
        S=[x[2] for x in A];sg=sign(sum(S));rs=robust(S)
        minutes=defaultdict(list)
        for _,t,x,_ in A:minutes[t//60_000].append(x)
        count=sign(sum(map(sign,S)))
        majority=sign(sum(sign(sum(x)) for x in minutes.values()))
        z=Counter(n=1,volume_zero=int(sg==0),volume_sign_unstable=int(not rs),count_diff=int(count!=sg),
            minute_diff=int(majority!=sg),volume_opposite_count=int(count*sg<0),volume_opposite_minute=int(majority*sg<0))
        if sg:
            d=sum(S)-(max(S) if sg>0 else min(S));z.update(single_zero=int(not d),single_inverts=int(sign(d)*sg<0))
        if len(A)==1 or A[-1][1]!=A[-2][1]:
            z.update(last_unique=1,last_removal_changes=int(sign(sum(S[:-1]))!=sg),unstable_last_unique=int(not rs))
        stats.update(z);years[k[:4]].update(z)
    assert stats['n']==44
    print(json.dumps(dict(fixture_words=n,stats=stats,years=years),indent=2))
if __name__=='__main__':main(sys.argv[1])
