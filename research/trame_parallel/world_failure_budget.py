"""Five-block miss accounting for frozen world-token forecasts (no refit)."""
import json,sys
from itertools import combinations
from pathlib import Path
from hashlib import sha256
import numpy as np
from research.token_grammar.worldtoken_d1_839 import NAMES
PINS=(
 ("H1",6599,143,"81ec884fed66bc26348975ec6ad1b764ef4273599ab11c8cf7dfade902677b70"),
 ("D1",274,6,"a3e07015460aba8676d3cab31d4dd93f9f9ee9adcead47b042b87e8c72dd2286"),
)

def tally(success):
    bad=~success
    k=bad.sum(1)
    n=len(k)
    total=int((k==0).sum())
    shares=(bad/np.maximum(k,1)[:,None]).sum(0)
    assert np.isclose(shares.sum(),n-total,atol=1e-10)
    effects={}
    for i in range(len(NAMES)+1):
        for who in combinations(range(len(NAMES)),i):
            key="+".join(NAMES[j] for j in who) or "none"
            keep=np.ones(len(NAMES),bool);keep[list(who)]=False
            effects[key]=int(success[:,keep].all(1).sum())
            if i==1:
                assert effects[key]-total==int(((k==1)&bad[:,who[0]]).sum())
    return {"n":n,"exact":total,"wrong_counts":np.bincount(k,minlength=6).tolist(),
            "attributed_failures":dict(zip(NAMES,shares.tolist())),"oracle_exact":effects}

def run(paths):
    check=tally(np.array([[1,1,1,1,1],[0,1,1,1,1],[0,0,1,1,1]],bool))
    assert check["attributed_failures"]["BTCUSD"]==1.5 and check["oracle_exact"]["BTCUSD"]==2
    data={}
    for (name,n,exact,pin),p in zip(PINS,paths,strict=True):
        assert sha256(p.read_bytes()).hexdigest()==pin
        with np.load(p,allow_pickle=False) as d:
            t=d["t"].astype("datetime64[s]")
            assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64("2022-01-01")
            def ok(m):
                s=d[m+"_mask"];w=d[m+"_payload"]
                return (d[m+"_conditional_mask"].argmax(1)==s)&((s!=2)|(d[m+"_conditional_word"].argmax(1)==w))
            a=np.stack([ok(m) for m in NAMES],1)
            events=(d["M2_mask"]==2)|(d["CPI_mask"]==2)
        q=tally(a);at=tally(a[events]);other=tally(a[~events])
        assert q["exact"]==exact and events.sum()==17 and at["exact"]==0
        data[name]={"all":q,"macro_update":at,"other":other,"array_sha256":pin}
    print(json.dumps(data,sort_keys=True,indent=2))
if __name__=="__main__":run(list(map(Path,sys.argv[1:])))
