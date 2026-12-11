"""Independent block-pass implementation of scheduled token boundaries."""
import json
from collections import Counter
import numpy as np
from research.trame_parallel.gram_two_token_scheduled_bands import stream
TABLE=np.array([[3,3],[2,4],[4,2],[4,4]])

def table(prev,last):
    if prev==0 or last==0:return 3
    return 0 if prev*last<0 else 1 if last>0 else 2

def parse(x,mode="dynamic",cdf=None,seed=217):
    n=len(x); s=np.r_[0,np.cumsum(x)];kept=[]; a=b=0;i=0
    rng=np.random.default_rng(seed)
    while i<n:
        if mode=="dynamic":rule=table(a,b)
        elif mode=="static":rule=0
        elif mode=="last":rule=1 if b>0 else 2 if b<0 else 3
        elif mode=="periodic":rule=len(kept)%4
        elif mode=="iid":rule=min(3,int(np.searchsorted(cdf,rng.random(),side="right")))
        elif mode=="fixed":rule=0
        else:raise ValueError(mode)
        l,u=TABLE[rule]
        ix=np.arange(i+2,min(n,i+6)+1)
        z=s[ix]-s[i]
        hit=np.flatnonzero(((z<=-l)|(z>=u)|(ix-i==6)) if mode!="fixed" else (ix-i==4))
        if not len(hit):break
        j=int(ix[hit[0]]); bal=int(s[j]-s[i]);a,b=b,int(np.sign(bal))
        kept.append((i,j,rule,bal,b));i=j
    return tuple(kept)

def run():
    rng=np.random.default_rng(349);x=rng.choice([-2,-1,1,2],20000)
    p=parse(x);assert p==stream([int(z) for z in x])
    c=Counter(z[2] for z in p if 64<=z[1]<10000)
    cdf=np.cumsum([c[i] for i in range(4)])/sum(c.values())
    ab=[parse(x,m,cdf) for m in ("dynamic","static","last","periodic","iid","fixed")]
    cuts=np.arange(17,len(x),853)
    for cut in cuts:
        for m,t in zip(("dynamic","static","last","periodic","iid","fixed"),ab):
            assert parse(x[:cut],m,cdf)==tuple(z for z in t if z[1]<=cut)
    strict=lambda z:{r[1] for r in z if 10000<=r[1]<=len(x)}
    good=strict(ab[0]); end={}
    for m,t in zip(("dynamic","static","last","periodic","iid","fixed"),ab):
        marks=strict(t);end[m]=dict(closes=len(marks),overlap=len(good&marks),union=len(good|marks),mode={int(k):int(v) for k,v in Counter(z[2] for z in t if z[1]>=10000).items()})
    print(json.dumps(dict(train_mode_counts=c,monitor_synthetic=end,prefix_checks=len(cuts)*6),sort_keys=True,indent=2))
if __name__=="__main__":run()
