"""Audit sparse dictionary closure on already observed BTC body words."""
from functools import lru_cache
from pathlib import Path
from hashlib import sha256
import json
from collections import Counter
import numpy as np
from research.token_grammar import circlepivot_h1_987 as h,circlepivot_d1_899 as daily

def dictionary(s,sparse):
    return set(iter("012"))|{s[i:i+n] for n in (2,3) for i in range(len(s)-n+1) if not sparse or n==3 or i==0}
def parse(w,d):
    for k in range(3,len(w)+1):
        p=w[:k];g=i=0
        while i<k:
            n=min(3,k-i)
            while p[i:i+n] not in d:n-=1
            g+=1;i+=n
        best=[0]+[k]*k
        for i in range(1,k+1):
            best[i]=1+min(best[i-n] for n in range(1,min(3,i)+1) if p[i-n:i] in d)
        assert best[k]<=g
        if best[k]<g:return k,g-best[k]
    return 0,0

@lru_cache(maxsize=60000)
def compare(s):
    a,b=s[:5],s[5:]
    return (parse(b,dictionary(a,True)),parse(b,dictionary(a[::-1],True)),
        parse(b,dictionary(''.join(sorted(a)),True)),parse(b,dictionary(a,False)))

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
        assert f==(0,0)
        c['native']+=bool(a[0]);c['reverse']+=bool(b[0]);c['sorted']+=bool(d[0])
        c['native_vs_reverse']+=a[0]!=b[0];c['native_vs_sorted']+=a[0]!=d[0]
        if a[0]:c['native_len_'+str(a[0])]+=1
    return dict(n=n,**c)
def run():
    assert compare("0000100001")[0]==(5,1) and compare("0000100010")[0]==(0,0)
    root=Path(".");f=root/"input";tr=h.tr
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=h.read("H1",f,tr.H1);a,_=tr.hourly(root,54);b,_=tr.daily_record(root,38)
    assert max(a['t'].max(),b['t'].max())<tr.END
    daily.check_midnight(1577836800)
    return dict(h1=market(ht,hx,a['t']-3*tr.H1),d1=market(ht,hx,b['t']-2*tr.DAY),source=tr.SOURCE)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
