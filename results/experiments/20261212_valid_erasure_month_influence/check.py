import argparse,json
from pathlib import Path
from collections import Counter
import numpy as np
from source_input import read,H,END
from duration_input import packets,SPLIT
from daily_input import gather,bootstrap,DAY
from twin_input import daily
from point_input import pinned,PILOT,TWIN,bump,expit,logit
from research.token_grammar import triscope as tr

def stats(y,p,q,r):
    a=(p>r)==y
    b=(q>r)==y
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    return dict(n=len(y),candidate=float(w@a),TWIN=float(w@b),
                candidate_brier=float(np.mean((p-y)**2)),TWIN_brier=float(np.mean((q-y)**2)),
                fixes=int((a&~b).sum()),harms=int((b&~a).sum()))
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('twin');ap.add_argument('candidate');args=ap.parse_args()
    base=pinned(args.twin,TWIN);model=pinned(args.candidate,PILOT)
    grid,P,_=packets()
    delay=[(None,)*3]+P[:-1]
    cut=(SPLIT-grid[0])//H
    grid,delay=grid[cut:],delay[cut:]
    tt,raw=read('H1',Path('input'),H)
    k=np.searchsorted(tt,END)
    t,v=daily(tt[:k]-H,raw[:k,3])
    closes=dict(zip(t,v[:,-1]))
    batch=gather(grid,delay,[s for s in grid if s%DAY==0],None)
    r,pin=tr.daily_record(Path('.'),38)
    assert pin=='d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b'
    end,y,prior,q=(r[k] for k in ('t','y','prior','additive'))
    sem=(end-DAY>=SPLIT)&(end<END)
    end,y,prior,q=(a[sem] for a in (end,y,prior,q))
    assert np.array_equal([closes[t]>closes[t-DAY] for t in end],y) and np.all(prior==base['prior'])
    eligible=np.array([t-DAY in batch and t-2*DAY in closes for t in end])
    assert eligible.sum()==147
    p=q.copy()
    for k,t in enumerate(end):
        if not eligible[k]:continue
        origin=t-DAY
        mom=np.log(closes[origin]/closes[origin-DAY])
        p[k]=expit(logit(q[k])+bump([mom,*batch[origin][1]],model))
    assert np.array_equal(p[~eligible],q[~eligible]) and end[0]-DAY not in batch
    months=(end-DAY).astype('datetime64[s]').astype('datetime64[M]')
    out={};by_class={}
    ah=(p>prior)==y;bh=(q>prior)==y
    for target in (False,True):
        f=y==target
        by_class[str(target)]=dict(n=int(f.sum()),fixes=int((f&ah&~bh).sum()),harms=int((f&bh&~ah).sum()))
    for u in np.unique(months):
        v=months==u
        out[str(u)]=dict(n=int(v.sum()),missing=int((v&~eligible).sum()),
            fixed=int((v&ah&~bh).sum()),harmed=int((v&bh&~ah).sum()),
            remaining=stats(y[~v],p[~v],q[~v],prior[~v]))
    print(json.dumps(dict(all=stats(y,p,q,prior),by_month=out,by_class=by_class),sort_keys=True))
