from itertools import product
from collections import Counter
import json
from parent import parse,reference,IV,ORD

def main():
    c=Counter()
    for rng in product(IV,repeat=4):
        for signs in product((-1,1),repeat=4):
            xs=tuple((s,a,b,i//2,signs[i]) for i,(s,(a,b)) in enumerate(zip(ORD,rng)))
            k,vs=parse(xs)
            if vs is None:continue
            base=reference(xs)[0]
            options=[[(a,b)]+([(t,t) for t in range(a,b+1)] if a<b else []) for a,b in rng]
            for comb in product(*options):
                if comb==rng:continue
                ys=tuple((x[0],a,b,x[3],x[4]) for x,(a,b) in zip(xs,comb))
                kl,vl=parse(ys)
                if vl is None:
                    c["invalid"]+=1
                    continue
                assert vl<=vs
                c["valid"]+=1
                if k=="closed":
                    assert (kl,vl)==(k,vs)
                    c["closed_stable"]+=1
                if k=="ambiguous" and kl=="closed":c["newly_closed"]+=1
                cur=reference(ys)[0]
                c["nominal_change"]+= cur!=base
                c["nominal_reversal"]+= cur*base==-1
    print(json.dumps(c,sort_keys=True))
if __name__=="__main__":
    main()
