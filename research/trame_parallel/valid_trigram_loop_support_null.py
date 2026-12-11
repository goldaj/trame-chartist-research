"""Compare exact TRIGRAM LOOP support under trained categorical nulls."""
from hashlib import sha256
from pathlib import Path
import json,numpy as np
from research.token_grammar import trigram_loop_swap_h1_1149 as m
tr=m.tr

def daily(t,rows):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(t[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]
    return days[keep],np.c_[rows[g[:,0],0],rows[g,1].max(1),rows[g,2].min(1),rows[g[:,-1],3],rows[g,4].sum(1)]

def one(ht,hx,day):
    path=Path(f"experiments-local/trigram_loop_swap_{'d1_1049' if day else 'h1_1149'}/a/private_predictions.npz")
    with np.load(path,allow_pickle=False) as x:t=x['t'].copy()
    assert len(t)==(1826 if day else 43800) and max(t)<tr.END
    ht,hx=daily(ht,hx) if day else (ht,hx);step=tr.DAY if day else tr.H1
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp('2013-01-01'))&(ht<stamp('2017-01-01')-20*step)]
    end=np.r_[ts,t]-(2 if day else 3)*step
    grid=end[:,None]-step*np.arange(m.C+m.W-1,-1,-1)
    j=np.minimum(np.searchsorted(ht,grid),len(ht)-1)
    o,h,l,c,v=[hx[j,k] for k in range(5)]
    good=(ht[j]==grid).all(1)&(o>0).all(1)&(l>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    dx=c[:,m.C:]-o[:,m.C:]
    tau=.1*(h[:,m.C:]-l[:,m.C:])
    w=1+(dx>tau).astype(int)-(dx< -tau).astype(int)
    train=w[:len(ts)][good[:len(ts)]]
    test=w[len(ts):][good[len(ts):]]
    freq=(np.bincount(train.ravel(),minlength=3)+1).astype(float);freq/=freq.sum()
    first=(np.bincount(train[:,0],minlength=3)+1).astype(float);first/=first.sum()
    pairs=(np.bincount((train[:,:-1]*3+train[:,1:]).ravel(),minlength=9).reshape(3,3)+1).astype(float)
    nxt=pairs/pairs.sum(1,keepdims=True)
    words=(np.arange(3**m.W)[:,None]//m.POW)%3
    pmf_iid=np.prod(freq[words],axis=1)
    pmf_order=first[words[:,0]]*np.prod(nxt[words[:,:-1],words[:,1:]],axis=1)
    assert np.isclose(pmf_iid.sum(),1) and np.isclose(pmf_order.sum(),1)
    ct,ce=m.TABLE[:,0]>0,m.TABLE[:,-1]>0
    assert ct.sum()==1016 and ce.sum()==1288
    ti=test@m.POW;trn=train@m.POW
    assert len(test)==len(t) and int(ct[ti].sum())==(0 if day else 17)
    stat=lambda p:dict(close_fraction=float(p[ct].sum()),eligible_fraction=float(p[ce].sum()),expected_close=float(len(test)*p[ct].sum()),expected_eligible=float(len(test)*p[ce].sum()))
    return dict(train_windows=len(train),test_windows=len(test),observed_closures=int(ct[ti].sum()),observed_eligibility=int(ce[ti].sum()),train_closures=int(ct[trn].sum()),train_eligibility=int(ce[trn].sum()),
        train_frequency=freq.tolist(),transition=nxt.tolist(),monitor_frequency=(np.bincount(test.ravel(),minlength=3)/test.size).tolist(),uniform=stat(np.repeat(1/len(words),len(words))),iid=stat(pmf_iid),markov=stat(pmf_order))
if __name__=="__main__":
    f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=m.read("H1",f,tr.H1)
    print(json.dumps({tag:one(ht,hx,day) for tag,day in [('H1',False),('D1',True)]},indent=2,sort_keys=True))
