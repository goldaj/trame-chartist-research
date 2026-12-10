"""Can two local supply words recover the stablecoin relationship word?"""
from collections import Counter,defaultdict
from datetime import timedelta
from pathlib import Path
import json,sys
from research.trame_parallel.world_stable_share import read,classify

def lex(a,b):
    return ((classify(a[1]/a[0]),classify(b[1]/b[0])),
            (classify((a[1]+b[1])/(a[0]+b[0])),
             classify((a[1]/(a[1]+b[1]))/(a[0]/(a[0]+b[0])))))

def bank(a,b,step):
    c=defaultdict(Counter);test=[];pri=Counter();days=a.keys()&b.keys()
    for t in sorted(days):
        if not all(t-timedelta(days=i) in days for i in range(step+1)):continue
        s=t-timedelta(days=step);x,y=lex((a[s],a[t]),(b[s],b[t]))
        if t.year==2019:c[x][y]+=1;pri[y]+=1
        else:test.append((x,y))
    def mode(c):return min(c,key=lambda y:(-c[y],y))
    lookup={x:mode(v) for x,v in c.items()}
    tab=defaultdict(Counter)
    matches=Counter()
    for x,y in test:
        a=lookup.get(x,mode(pri));b=mode(pri)
        tab[x][y]+=1
        matches["trained_both"]+=a==y
        matches["constant_both"]+=b==y
        matches["trained_total"]+=a[0]==y[0]
        matches["trained_share"]+=a[1]==y[1]
        matches["unknown_inputs"]+=x not in lookup
    return dict(train=pri.total(),evaluation=len(test),matches=matches,
                same_word_oracle_ceiling=sum(max(v.values()) for v in tab.values()),
                ambiguous_inputs=sum(len(v)>1 for v in tab.values()))

if __name__=="__main__":
    assert lex((1000,1010),(1000,1070))[0] == lex((1000,1070),(1000,1010))[0]
    assert lex((1000,1010),(1000,1070))[1] != lex((1000,1070),(1000,1010))[1]
    z=read(Path(sys.argv[1]),"SplyCur")
    print(json.dumps({i:bank(z["usdc"],z["usdt_eth"],i) for i in (1,7)},sort_keys=True,indent=2))
