"""Audit majority-adjusted threshold improvements on BTC body amplitude and volume."""
from functools import lru_cache
from pathlib import Path
from hashlib import sha256
import json
from collections import Counter
import numpy as np
from research.token_grammar import circlepivot_h1_987 as h,circlepivot_d1_899 as daily

from research.trame_parallel.valid_dialect_market import words

def detect(a,y,z):
    n=len(a)
    err=np.zeros((n,2,5),dtype=int);seen=np.zeros((n,2,2),dtype=int)
    first=np.zeros((n,3),dtype=int);diff=np.zeros((n,3),dtype=int)
    idx=np.arange(n);levels=np.arange(5)
    for i in range(a.shape[1]):
        err[idx,z[:,i]]+=(a[:,i,None]>=levels)!=y[:,i,None]
        seen[idx,z[:,i],y[:,i].astype(int)]+=1
        local=err.min(2).sum(1);pooled=err.sum(1).min(1);majority=seen.min(2).sum(1)
        full=np.all(seen>0,axis=(1,2))
        assert np.all(local<=majority) and np.all(local<=pooled)
        for j,q in enumerate(((pooled-local>=2)&(majority-local>=1),pooled-local>=2,(local==0)&(pooled>0))):
            new=(first[:,j]==0)&q&full;first[new,j]=i+1;diff[new,j]=local[new]
    return np.stack((first,diff),axis=-1)

def market(t,rows,end):
    a,y,z,ok=words(t,rows,end);q=detect(a,y,z)
    q0=detect(a,y,np.broadcast_to((np.arange(a.shape[1])%2)[None,:],a.shape))
    u,v,w=q[:,:,0].T
    return dict(n=int(ok.sum()),n_total=len(end),main=int((u>0).sum()),without_majority=int((v>0).sum()),perfect=int((w>0).sum()),
            nonzero_loss=int(((u>0)&(q[:,0,1]>0)).sum()),
            alternate=int((q0[:,0,0]>0).sum()),different_alt=int((u!=q0[:,0,0]).sum()))

def run():
    a=np.array([[0,1,2,3]]);y=np.array([[False,True,False,True]]);z=np.array([[0,0,1,1]])
    assert detect(a,y,z)[0,:,0].tolist()==[0,0,4]
    root=Path(".");f=root/"input";tr=h.tr
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=h.read("H1",f,tr.H1);a,_=tr.hourly(root,54);b,_=tr.daily_record(root,38)
    assert max(a['t'].max(),b['t'].max())<tr.END
    daily.check_midnight(1577836800)
    return dict(h1=market(ht,hx,a['t']-3*tr.H1),d1=market(ht,hx,b['t']-2*tr.DAY),source=tr.SOURCE)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
