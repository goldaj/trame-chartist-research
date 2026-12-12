import json
from itertools import combinations
from collections import Counter
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import numpy as np
from research.token_grammar.wickchoir import read
H=3600
START=1483228800
END=1640995200

def match(v,strong):
    inc,dec=[],[]
    for i,j,k in combinations(range(len(v)),3):
        q=(1<<i)|(1<<j)|(1<<k)
        if v[i]<v[j]<v[k]:inc.append(q)
        if v[i]>v[j]>v[k]:dec.append(q)
    return any(not (a&b) for a in inc for b in dec) if strong else bool(inc and dec)
def parse(t,c,mode):
    p=[];out=[];last=-1
    for v,y in zip(t,c):
        if v-last!=H:p=[]
        last=v;p.append(y)
        if mode=='fixed':
            if len(p)==8:out.append((v,len(p),True));p=[]
            continue
        ready=len(p)>=(6 if mode=='disjoint' else 5) and match(p,mode=='disjoint')
        if ready or len(p)==10:
            out.append((v,len(p),ready));p=[]
    return out
if __name__=='__main__':
    assert match([0,2,1,6,3,5,4],True)
    assert not match([0,3,2,6,1,5,4],True) and match([0,3,2,6,1,5,4],False)
    t,a=read('H1',Path('input'),H)
    cap=int(np.searchsorted(t,END));t,a=t[:cap],a[:cap]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    c=a[t>=START,3];t=t[t>=START]
    res={}
    for mode in ('disjoint','shared','fixed'):
        e=parse(t,c,mode);m=len(t)//2
        assert parse(t[:m],c[:m],mode)==[r for r in e if r[0]<t[m]]
        assert parse(t,c*2,mode)==e
        s={v for v,k,ok in e if ok}
        if mode=='disjoint':ref=s
        reach=s|{z+H for z in s}|{z-H for z in s}
        res[mode]=dict(successes=len(s),expired=sum(not z[2] for z in e),
          mean_length=float(np.mean([k for _,k,_ in e])),
          lengths=Counter(k for _,k,_ in e),by_year=Counter(datetime.fromtimestamp(int(v),timezone.utc).year for v in s),
          jaccard=len(s&ref)/len(s|ref),near_ref=len(reach&ref)/len(ref))
    print(json.dumps(dict(hours=len(t),source_sha=pin,results=res),sort_keys=True))
