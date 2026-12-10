"""Audit joint discrete opposition of BTC body words."""
from functools import lru_cache
from pathlib import Path
from hashlib import sha256
import json
from collections import Counter
import numpy as np
from research.token_grammar import circlepivot_h1_987 as h,circlepivot_d1_899 as daily

def cert(t,m,a):
    low=high=m-sum(a);n=len(a)
    for k in range(n+1):
        v=t+2*k-n
        if not v or (high>=0 if v>0 else low<=0):return False
        if k<n:low+=2*a[k];high+=2*a[n-1-k]
    return True

@lru_cache(maxsize=60000)
def compare(s):
    w=[int(x)-1 for x in s]
    first=[0]*4
    for n in range(4,len(w)+1):
        p=w[:n];tot=sum(p)
        weights=[2*i-n+1 for i in range(n)];a=[i for i,x in zip(weights,p) if not x]
        m=sum(x*y for x,y in zip(p,weights))
        r=sum(map(abs,a))
        both=abs(m)>r and abs(tot)>len(a) and m*tot<0
        joint=cert(tot,m,a)
        assert not both or joint
        for j,b in enumerate((joint,both,joint and not both,joint and m*tot<0)):
            if not first[j] and b:first[j]=n
    return first

def words(t,rows,end):
    grid=end[:,None]-h.tr.H1*np.arange(9,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    x=h.discretize(np.log(p[ok,:,3])-np.log(p[ok,:,0]),.0015)+1
    return (''.join(map(str,row)) for row in x),int(ok.sum())

def market(t,rows,end):
    sx,n=words(t,rows,end);c=Counter()
    for s in sx:
        a,b,d,f=compare(s)
        assert not b or 0<a<=b
        c["joint"]+=bool(a);c["both"]+=bool(b);c["any_without_marginal"]+=bool(d);c["literal_conflict"]+=bool(f)
        c["changed"]+=a!=b;c["same_nonzero"]+=a==b and a>0
        c["joint_only"]+=bool(a) and not b
        if a:c["n_"+str(a)]+=1
    return dict(n=n,**c)
def run():
    assert compare("12002")==[5,0,5,0]
    root=Path(".");f=root/"input";tr=h.tr
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=h.read("H1",f,tr.H1);a,_=tr.hourly(root,54);b,_=tr.daily_record(root,38)
    assert max(a['t'].max(),b['t'].max())<tr.END
    daily.check_midnight(1577836800)
    return dict(h1=market(ht,hx,a['t']-3*tr.H1),d1=market(ht,hx,b['t']-2*tr.DAY),source=tr.SOURCE)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
