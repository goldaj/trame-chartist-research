from h1_bitfinex_first_passage_pilot import gate,passage
from pathlib import Path
from collections import defaultdict, Counter
import json,sys
def run(p):
    C,G=gate(p);assert G['admitted']
    D=defaultdict(dict)
    for k,(t,P) in C.items():D[k[:8]][int(k[-2:])]=passage(P,(t-300)*1000)
    out=defaultdict(Counter)
    for d,H in D.items():
        a,b=zip(*H.values())
        for y in (d[:4],'all'):
            m=out[y];m[f'days_{len(H)}']+=1
            if len(H)!=3:continue
            aa=a[0]!=0 and all(x==a[0] for x in a)
            bb=b[0]!=0 and all(x==b[0] for x in b)
            h=next(iter({1,7,13,19}-set(H)))
            m[f'missing_hour_{h:02d}']+=1
            m['new_first_guaranteed']+=aa;m['new_terminal_guaranteed']+=bb
            m['guaranteed_both']+=aa and bb
            m['guaranteed_opposite']+=aa and bb and a[0]!=b[0]
            m['first_majority_but_uncertain']+=any(a.count(z)>=2 for z in (-1,1)) and not aa
            m['terminal_majority_but_uncertain']+=any(b.count(z)>=2 for z in (-1,1)) and not bb
    return dict(manifest_sha256=G['manifest_sha256'],years=out)
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1])),indent=2))
