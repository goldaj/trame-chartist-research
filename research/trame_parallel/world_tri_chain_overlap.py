"""World: chain clock joined to BTC/SP500/PAXG on shared interval boundaries."""
from collections import Counter
import json,sys,numpy as np
from pathlib import Path
from hashlib import sha256
from research.token_grammar.worldblock_h1_906 import PIN,parse
from research.trame_parallel.world_index_gold_joint_support import inputs,load,END
H=3600000
def run(path):
    raw=Path("exotic393/private/tape.csv").read_bytes()
    assert sha256(raw).hexdigest()==PIN
    book,amb=parse(raw);assert not amb and len(book)==72693
    h=np.array(sorted(book));times=np.array([book[i] for i in h])
    assert (np.diff(times)>=0).all()
    ok=h[6:]-h[:-6]==6;seen=times[6:][ok]+H
    gaps=np.flatnonzero(np.diff(h)!=1)
    g,_,_,_,_=load(Path("gold803/source"));g={t:x for t,x in g.items() if t<END}
    cnt=Counter();classes={}
    for u,v,_,_ in inputs(path):
        if not all(t in g for t in (u,v,u-3600,v-3600)):continue
        cnt["price_common"]+=1
        a,b=1000*u,1000*v
        if a<seen[0]+24*H or b>seen[-1]-24*H:cnt["out_of_chain_clock"]+=1;continue
        if any(a<=times[i+1]+24*H and b>=times[i]-24*H for i in gaps):cnt["near_chain_gap"]+=1;continue
        edge=np.searchsorted(seen,[a-H,b-H,a,b],side="right")
        actual=int(edge[3]-edge[2]);delayed=int(edge[1]-edge[0]);rate=actual*H/(b-a);lag=delayed*H/(b-a)
        sg=lambda d:int(d>6.5)-int(d<5.5)
        k="ordinary" if 23*H<=b-a<=25*H else "other";v0=classes.setdefault(k,Counter())
        cnt["chain_common"]+=1;v0["n"]+=1
        v0["rate_symbol_changed_lag1"]+=sg(rate)!=sg(lag)
        v0["strict_flip_lag1"]+=sg(rate)*sg(lag)<0
        v0["count_changed_lag1"]+=actual!=delayed
        v0["naive_24hour_class_changed"]+=sg(rate)!=sg(actual/24)
        assert np.searchsorted(seen[seen<=b],b,side="right")==edge[3]
    assert cnt["chain_common"]+cnt["out_of_chain_clock"]+cnt["near_chain_gap"]==cnt["price_common"]
    return dict(counts=cnt,subgroups=classes,source_sha256=PIN,fit=False,chain_gate="6 successors + 1h")
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
