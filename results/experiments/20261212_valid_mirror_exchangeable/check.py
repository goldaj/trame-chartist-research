from pathlib import Path
from hashlib import sha256
import numpy as np
from twin_input import DAY,H,END,read,daily,cohort,encode,fit,predict

PIN="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
def stamp(y):return int(np.datetime64(str(y),'s').astype(int))
def ba(y,hit):return 50*(hit[y].mean()+hit[~y].mean())
def normweights(y,w):
    out=w.astype(float).copy()
    for cl in (False,True):out[y==cl]/=out[y==cl].mean()
    return out
def ridge(h,y,w,g):
    lam=np.diag([0]+[.1]*(h.shape[1]-1))
    return np.clip(g@np.linalg.solve(h.T@(h*w[:,None])/len(y)+lam,
                                    h.T@(y*w)/len(y)),0,1)
def ci(y,d,mon):
    cells=[]
    for mo in np.unique(mon):
        j=mon==mo
        cells.append([j[y].sum(),j[~y].sum(),d[j&y].sum(),d[j&~y].sum()])
    cells=np.array(cells);rng=np.random.default_rng(20261212)
    z=cells[rng.integers(len(cells),size=(2000,len(cells)))].sum(1)
    return list(np.quantile(50*(z[:,2]/z[:,0]+z[:,3]/z[:,1]),[.025,.975]))
def encode_tokens(word,mode):
    st=0;ss=[]
    for end in range(4,len(word)+1):
        if end-st<4:continue
        a,b,c,d=word[end-4:end]
        yes=(bool(a) and d==-a and c==-b if mode==0 else
             bool(a and d) and a+b+c+d==0 if mode==1 else True)
        if yes:
            st=end;ss.append(a)
    return (len(ss)/6, sum(ss)/len(ss) if ss else 0,(len(word)-st)/24,sum(word[st:])/24)
from functools import lru_cache
from collections import Counter
from itertools import product
from math import factorial
@lru_cache(None)
def no(counts,tail):
    if not sum(counts):return 1
    n=0
    for j,k in enumerate(counts):
        if not k:continue
        d=j-1
        if len(tail)==3:
            a,b,c=tail
            if a and a==-d and b==-c:continue
        r=list(counts);r[j]-=1
        n+=no(tuple(r),(tail+(d,))[-3:])
    return n

def tally(w):return tuple(w.count(j) for j in (-1,0,1))
def main():
    for length in (4,8):
        counts=Counter()
        for w in product((-1,0,1),repeat=length):
            k=tally(w);counts[k]+=int(encode_tokens(w,0)[0]==0)
        assert all(no(k,())==n for k,n in counts.items())
    ht,h=read('H1',Path('input'),H);n=np.searchsorted(ht,END);ht,h=ht[:n],h[:n]
    assert sha256(ht.astype('<i8').tobytes()+h.astype('<f8').tobytes()).hexdigest()==PIN
    t,p=daily(ht-H,h[:,3])
    i=cohort(t);target=t[i+1];o=t[i];assert np.all(target-o==DAY)
    valid=(target>=stamp(2017))&(target<stamp(2022))
    t=target[valid];i=i[valid]
    assert len(t)==1826 and np.all(np.diff(t)==DAY)
    rr=np.diff(np.log(np.c_[p[i-1,-1],p[i]]),axis=1);assert rr.shape==(1826,24)
    word=(rr>=.0005).astype(int)-(rr<=-.0005).astype(int)
    a=[];b=[];sets=set()
    for row in word.tolist():
        k=tally(row);sets.add(k)
        a.append(encode_tokens(row,0)[0]==0)
        b.append(no(k,())*np.prod([factorial(x) for x in k],dtype=object)/factorial(24))
    a,b=np.array(a),np.array(b)
    assert a.sum()==54
    d=a-b
    print('histograms',len(sets),'observed and expected',a.sum(),b.sum(),'pct-point delta of zero',100*d.mean())
    mon=t.astype('datetime64[s]').astype('datetime64[M]')
    cells=np.array([[d[mon==m].sum(),(mon==m).sum()] for m in np.unique(mon)])
    z=cells[np.random.default_rng(20261212).integers(len(cells),size=(2000,len(cells)))].sum(1)
    print('delta CI',np.quantile(100*z[:,0]/z[:,1],[.025,.975]))
    for yr in range(2017,2022):
        j=(t>=stamp(yr))&(t<stamp(yr+1))
        print(yr,int(j.sum()),int(a[j].sum()),b[j].sum(),100*d[j].mean())
if __name__=='__main__':main()
