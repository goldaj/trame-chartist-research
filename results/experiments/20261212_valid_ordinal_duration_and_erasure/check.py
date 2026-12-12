import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from ord_input import H,START,END,read,combinations,match
SEED=20261212
MASK=(1<<32)-1

def erasure(v):
    inc=dec=(1<<len(v))-1
    for i,j,k in combinations(range(len(v)),3):
        q=(1<<i)|(1<<j)|(1<<k)
        if v[i]<v[j]<v[k]:inc&=q
        if v[i]>v[j]>v[k]:dec&=q
        if not inc and not dec:return True
    return False

def unit(seed,hour):
    x=(seed+(hour+1)*0x9e3779b9)&MASK
    x=((x^(x>>16))*0x21f0aaad)&MASK
    x=((x^(x>>15))*0x735a2d97)&MASK
    return (x^(x>>15))/(1<<32)

def stream(t,c,mode,h=None):
    seen=[];prior=-1;out=[]
    for stamp,val in zip(t,c):
        if stamp-prior!=H:
            if seen:out.append((stamp,len(seen),'censor'))
            seen=[]
        prior=stamp;seen.append(val);n=len(seen)
        flag=match(seen,True) if mode=='disjoint' and n>=6 else False
        if mode=='erasure' and n>=5:flag=erasure(seen)
        if mode=='clock':flag=unit(SEED,int(stamp)//H)<h[n]
        if flag or n==10:
            out.append((stamp,n,'close' if flag else 'expire'))
            seen=[]
    if seen:out.append((prior+H,len(seen),'censor'))
    return out

def estimate(events):
    risk=np.zeros(11,int);cl=np.zeros(11,int)
    for t,n,a in events:
        risk[1:n+1]+=1
        if a=='close':cl[n]+=1
    return np.divide(cl,risk,out=np.zeros(11),where=risk>0),risk,cl

if __name__=='__main__':
    assert erasure([1,0,4,3,2,7,6,5]) and not match([1,0,4,3,2,7,6,5],True)
    assert match([0,1,2,3,4,7,6,5],True) and not erasure([0,1,2,3,4,7,6,5])
    hz,_,_=estimate([(0,3,'close'),(1,3,'censor')])
    assert hz[2]==0 and hz[3]==.5
    t,a=read('H1',Path('input'),H)
    cap=int(np.searchsorted(t,END));t,a=t[:cap],a[:cap]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    i=np.searchsorted(t,START)
    h,risk,cl=estimate(stream(t[:i],a[:i,3],'disjoint'))
    t,c=t[i:],a[i:,3]
    res={}
    for mode in ('disjoint','erasure','clock'):
        e=stream(t,c,mode,h);m=len(t)//2
        assert [x for x in stream(t[:m],c[:m],mode,h) if x[0]<t[m]]==[x for x in e if x[0]<t[m]]
        v=np.array([n for _,n,status in e if status!='censor'])
        freq=np.bincount(v,minlength=11)/len(v)
        s={int(stamp) for stamp,n,ev in e if ev=='close'}
        if mode=='disjoint':rf=freq;mean=v.mean();ref=s
        close=len(s);count=len(v)
        near=s|{x+H for x in s}|{x-H for x in s}
        res[mode]=dict(closed=close,expired=count-close,censored=sum(ev=='censor' for _,_,ev in e),
          mean=float(v.mean()),relative_duration=float(v.mean()/mean-1),TV=float(.5*abs(freq-rf).sum()),
          exact_jaccard=len(s&ref)/len(s|ref),near_ref=len(near&ref)/len(ref))
    print(json.dumps(dict(hours=len(t),hazard=h.tolist(),risk=risk.tolist(),train_close=cl.tolist(),results=res),sort_keys=True))
