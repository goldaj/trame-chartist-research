"""World: matched BTC/S&P/PAXG interval availability and sign support."""
from collections import Counter
import json,sys,numpy as np
from pathlib import Path
from research.trame_parallel.world_sp500_past_beta_support import inputs
from research.token_grammar.goldnumeraire_803_719 import load
from research.token_grammar.triscope import END
def run(path):
    R=inputs(path);g,pins,_,_,_=load(Path("gold803/source"))
    g={t:p for t,p in g.items() if t<END}
    assert max(g)<END
    first=min(g);a=Counter();reg=Counter();sets={}
    sign=lambda x:int(x>.001)-int(x<-.001)
    for u,v,bc,sp in R:
        if u<first:continue
        a["covered_period"]+=1
        if not all(t in g and g[t]>0 for t in (u,v,u-3600,v-3600)):
            a["missing_endpoint"]+=1;continue
        au,bu=(np.log(g[v]/g[u]),np.log(g[v-3600]/g[u-3600]))
        co="ordinary" if 23*3600<=v-u<=25*3600 else "other"
        now=(sign(bc),sign(sp),sign(au));lag=(sign(bc),sign(sp),sign(bu))
        a["common"]+=1
        cell=sets.setdefault(co,Counter())
        cell["n"]+=1
        cell["gold_changes_world_word"]+=now!=lag
        cell["gold_strict_flip"]+=now[-1]*lag[-1]<0
        cell["distinct_gold_against_agreeing_BTC_and_SP"]+=now[0]==now[1] and now[0]*now[2]<0
        cell["distinct_gold_against_agreeing_BTC_and_SP_lag"]+=lag[0]==lag[1] and lag[0]*lag[2]<0
        cell["all_agree_nonneutral"]+=now[0]!=0 and now[0]==now[1]==now[2]
        reg[" ".join(map(str,now))]+=1
    assert a["common"]+a["missing_endpoint"]==a["covered_period"]
    return dict(coverage=a,clock_class=sets,symbol_support=reg,paxg_pins=pins,fit=False)
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
