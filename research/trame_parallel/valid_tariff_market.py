"""Audit weighted dictionary closure on already observed BTC body words."""
from functools import lru_cache
from pathlib import Path
from hashlib import sha256
import json
from collections import Counter
import numpy as np
from research.token_grammar import circlepivot_h1_987 as h,circlepivot_d1_899 as daily

def dictionary(s,mode):
    count=Counter(s[i:i+n] for n in (2,3) for i in range(len(s)-n+1))
    return {'0':9,'1':9,'2':9,**{w:9+3*len(w)-(3*(n.bit_length()-1) if mode=='weighted' else 0) for w,n in count.items()}}

def parse(w,d):
    for k in range(3,len(w)+1):
        p=w[:k];g=i=0
        while i<k:
            n,price=1,d[p[i]]
            for a in range(2,min(3,k-i)+1):
                q=d.get(p[i:i+a])
                if q is not None and q*n<=price*a:n,price=a,q
            g+=price;i+=n
        best=[0]+[k*9]*k
        for i in range(1,k+1):
            best[i]=min(best[i-n]+d[p[i-n:i]] for n in range(1,min(3,i)+1) if p[i-n:i] in d)
        assert best[k]<=g
        if best[k]<g:return k,g-best[k]
    return 0,0

@lru_cache(maxsize=60000)
def compare(s):
    a,b=s[:5],s[5:]
    return (parse(b,dictionary(a,'weighted')),parse(b,dictionary(a[::-1],'weighted')),
        parse(b,dictionary(a,'fixed')))

def words(t,rows,end):
    grid=end[:,None]-h.tr.H1*np.arange(9,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    x=h.discretize(np.log(p[ok,:,3])-np.log(p[ok,:,0]),.0015)+1
    return (''.join(map(str,row)) for row in x),int(ok.sum())

def market(t,rows,end):
    sx,n=words(t,rows,end);c=Counter()
    for s in sx:
        a,b,d=compare(s)
        c['native']+=bool(a[0]);c['reverse']+=bool(b[0]);c['fixed']+=bool(d[0])
        c['native_vs_reverse']+=a[0]!=b[0];c['native_vs_fixed']+=a[0]!=d[0]
        if a[0]:
            p=s[5:5+a[0]]
            c['native_homogeneous']+=len(set(p))==1
            c['native_all_zero_body']+=set(p)=={'1'}
            c['native_len_'+str(a[0])]+=1
    return dict(n=n,**c)
def run():
    assert compare("0000000000")[0]==(3,3) and compare("0000000000")[2]==(0,0)
    root=Path(".");f=root/"input";tr=h.tr
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=h.read("H1",f,tr.H1);a,_=tr.hourly(root,54);b,_=tr.daily_record(root,38)
    assert max(a['t'].max(),b['t'].max())<tr.END
    daily.check_midnight(1577836800)
    return dict(h1=market(ht,hx,a['t']-3*tr.H1),d1=market(ht,hx,b['t']-2*tr.DAY),source=tr.SOURCE)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
