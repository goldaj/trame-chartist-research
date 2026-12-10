"""Measure label symmetry and resolution of stablecoin composition tokens."""
from collections import Counter
from datetime import timedelta
from pathlib import Path
import math,json,sys
from research.trame_parallel.world_stable_share import FILES,read,classify

def score(a,b,k):
    ds=a.keys()&b.keys();c=Counter()
    for t in sorted(ds):
        f=t-timedelta(days=k)
        if not all(t-timedelta(days=j) in ds for j in range(k+1)):continue
        x,y,u,v=a[f],b[f],a[t],b[t]
        sa=(u/(u+v))/(x/(x+y))
        sb=(v/(u+v))/(y/(x+y))
        odds=(u/v)/(x/y)
        p,q,r=classify(sa),-classify(sb),classify(odds)
        assert r==-classify(1/odds)
        assert not(p*q<0 or p*r<0 or q*r<0)
        if p or q:assert (p or q)==r
        c["n"]+=1
        c["marginal_disagreement"]+=p!=q
        c["usdc_only_detect"]+=p!=0 and q==0
        c["usdt_only_detect"]+=q!=0 and p==0
        c["odds_only_detect"]+=r!=0 and not(p or q)
        c["nonzero_odds"]+=r!=0
        c["total_vs_odds_diff"]+=classify((u+v)/(x+y))!=r
        c["early_usdc_major"]+=x>y
        if p!=q:c["larger_asset_share_is_silent"]+=(p==0 if x>y else q==0)
    return dict(c)
def run(path):
    z=read(path,"SplyCur")
    print(json.dumps({str(k):score(z["usdc"],z["usdt_eth"],k) for k in (1,7,30)},sort_keys=True,indent=2))
if __name__=="__main__":run(Path(sys.argv[1]))
