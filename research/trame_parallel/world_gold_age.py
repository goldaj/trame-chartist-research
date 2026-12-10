"""Lossless clock control before treating BTC/PAXG as an independently informative word."""
from pathlib import Path
import json
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as gold
from research.token_grammar.worldstate_h1_904 import terms
from research.token_grammar.worldtoken_d1_839 import tris
from research.token_grammar.triangleecho_h1_864 import tape
H=3600

def w(x):
    a=terms(x)
    return np.c_[a[:,4],tris(a[:,4],a[:,5],a[:,2])].astype(int)

def run():
    q=np.array([[0.,2.,1.,1.,5.,4.,3.]])
    np.testing.assert_array_equal(w(q),w(q+9))
    root=Path(".");b,bp,rej=tape(root,"BTCUSDT")
    g,gp,ng,z,_=gold.load(root/"gold803/source")
    ids=np.array(sorted(b));v=np.exp(np.array([b[t] for t in ids]))
    i=np.array(sorted(g));u=np.array([g[t] for t in i])
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=np.arange(stamp("2020-09-01"),stamp("2022-01-01"),H)
    grid=ts[:,None]-3*H-H*np.arange(6,-1,-1)
    x,good,_=gold.on_grid(grid,ids,v,0)
    bit=w(x)
    blocks={}
    seen=good.all(1)
    for lag in (0,1,6):
        a,b,k=gold.on_grid(grid-lag*H,i,u,0)
        assert not k[b].any()
        blocks[lag]=w(x-a);seen&=b.all(1)
    stats={}
    for lag,z0 in blocks.items():
        stats[lag]={"sign_agreement_with_USDT":int((z0[seen,0]==bit[seen,0]).sum()),
                    "word_agreement_with_USDT":int((z0[seen,1]==bit[seen,1]).sum()),
                    "word_change_vs_fresh_gold":int((z0[seen,1]!=blocks[0][seen,1]).sum())}
    print(json.dumps({"hour_targets":len(ts),"common_exact_windows":int(seen.sum()),"gold_positive_hours_source":len(g),
                      "paxg_zero_volume_excluded":z,"paxg_rejected_rows":ng,"btc_rejected_rows":rej,
                      "paxg_pins":gp,"btc_pins":bp,"diagnostics":stats},indent=2,sort_keys=True))
if __name__=="__main__":run()
