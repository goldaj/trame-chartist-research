"""Audit adversarially robust moment closure on observed BTC body words."""
from functools import lru_cache
from pathlib import Path
from hashlib import sha256
import json
from collections import Counter
import numpy as np
from research.token_grammar import circlepivot_h1_987 as h,circlepivot_d1_899 as daily

@lru_cache(maxsize=60000)
def compare(s):
    w=[int(x)-1 for x in s]
    first=[0]*4
    for n in range(4,len(w)+1):
        p=w[:n];tot=sum(p);k=p.count(0)
        m=sum(x*(2*i-n+1) for i,x in enumerate(p))
        r=sum(abs(2*i-n+1) for i,x in enumerate(p) if not x)
        conflict=m*tot<0
        for j,b in enumerate((conflict and abs(m)>r,conflict,abs(tot)>k,conflict and abs(m)>r and abs(tot)>k)):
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
        assert not a or 0<b<=a
        assert not f or 0<a<=f
        c["robust"]+=bool(a);c["plain"]+=bool(b);c["sum_only"]+=bool(d);c["both_robust"]+=bool(f)
        c["changed"]+=a!=b;c["same_nonzero"]+=a==b and a>0
        if a:c["n_"+str(a)]+=1
    return dict(n=n,**c)
def run():
    assert compare("00000001")==[0,8,4,0]
    root=Path(".");f=root/"input";tr=h.tr
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=h.read("H1",f,tr.H1);a,_=tr.hourly(root,54);b,_=tr.daily_record(root,38)
    assert max(a['t'].max(),b['t'].max())<tr.END
    daily.check_midnight(1577836800)
    return dict(h1=market(ht,hx,a['t']-3*tr.H1),d1=market(ht,hx,b['t']-2*tr.DAY),source=tr.SOURCE)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
