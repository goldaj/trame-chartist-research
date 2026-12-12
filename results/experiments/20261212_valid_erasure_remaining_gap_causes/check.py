import sys,json
from collections import Counter
import numpy as np
from source_input import assets,read,FIRST,END,H,vec
from july_input import addition,JULY,AUG
from pathlib import Path
from duration_input import SPLIT
DAY=24*H
def reasons(cur,prev):
    if cur is None:return "absent_current"
    if prev is None:return "absent_previous"
    if not np.isfinite((*cur,*prev)).all() or min(*cur,*prev)<=0:return "invalid_nonpositive"
    return None

if __name__=="__main__":
    t,x=read('H1',Path('input'),H)
    k=np.searchsorted(t,END);t,x=t[:k],x[:k]
    B={int(tm):tuple(u) for tm,u in zip(t,x[:,[0,3,4]]) if FIRST-H<=tm<END}
    E,_=assets(Path(sys.argv[2]),'ETHUSDT');G,_=assets(Path(sys.argv[3]),'PAXGUSDT')
    add=addition(sys.argv[1])
    assert not(E.keys()&add.keys())
    E.update(add)
    n=0;ok=0;actual=0;slots=Counter();days=Counter();byasset=Counter(); gapbyasset={k:set() for k in ('BTC','ETH','PAXG')}
    for o in range(SPLIT,END-DAY,DAY):
        n+=1
        why=[]
        for i in range(24):
            origin=o-i*H
            s=origin-H
            if origin<SPLIT:
                why.append("beginning")
            for name,m in zip(("BTC","ETH","PAXG"),(B,E,G)):
                a,b=m.get(s),m.get(s-H)
                r=reasons(a,b)
                assert (r is None)==(vec(a,b) is not None)
                if r:
                    why.append(f"{name}:{r}")
                    byasset[name]+=1
                    gapbyasset[name].add((int(s),r))
        slots.update(why);days.update(set(why))
        ok+=not why
        actual+=not [r for r in why if r!="beginning"]
    assert n==183 and ok==179
    print(json.dumps(dict(origins=n,accepted=ok,hypothetical_no_beginning=actual,
         gap_occurrences=slots,affected_days=days,byasset=byasset,
         coincident_eth_paxg=len(gapbyasset['ETH']&gapbyasset['PAXG'])),sort_keys=True))
