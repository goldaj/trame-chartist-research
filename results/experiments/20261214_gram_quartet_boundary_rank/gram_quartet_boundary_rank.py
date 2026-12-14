from itertools import product
from collections import Counter
import json
PAIRS=('0001','0010','0011','0101','0111','1011')
def coeffs(w):
    c=Counter(w[j:j+4] for j in range(len(w)-3))
    return tuple(c[s]-c[s[::-1]] for s in PAIRS)
def reconstruct(w,d2):
    b=lambda s:int(w[:3]==s)-int(w[-3:]==s)
    u=b('000');v=d2+b('010')
    return u,d2,b('001')+b('100')+u-d2,v,-b('111'),v+b('101')
def run():
    out=Counter();candidates={};case=None
    for z in product('01',repeat=12):
        W=''.join(z);out['words']+=1
        for n in range(4,13):
            w=W[:n];d=coeffs(w);assert d==reconstruct(w,d[1])
            out['prefixes']+=1
            if w[:3]==w[-3:]:
                out['same_edges']+=1
                assert d==(0,d[1],-d[1],d[1],0,d[1])
                out['same_edges_nonzero']+=d[1]!=0
                if d[1] and case is None:case=dict(word=w,delta=d)
        w=W
        key=(w[:3],w[-3:]);candidates.setdefault(key,set()).add(coeffs(w)[1])
    out['edge_pairs_multiple_internal_values']=sum(len(s)>1 for s in candidates.values())
    out['edge_pairs_total']=len(candidates)
    return dict(counts=out,closed_fixture=case)
if __name__=='__main__':print(json.dumps(run(),indent=2))
