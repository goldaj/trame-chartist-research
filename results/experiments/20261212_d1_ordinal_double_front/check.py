from itertools import combinations, permutations
from pathlib import Path
from collections import Counter
import json
from hashlib import sha256
from datetime import datetime, timezone
import numpy as np
from research.token_grammar.wickchoir import read
END=1640995200
START=1483228800
H=3600
D=86400
PERM=(0,8,2,6,9,4,1,7,10,3,5,11)

def first(v,disjoint):
    inc=[]; dec=[]
    for k in range(2,len(v)):
        ni=[]; nd=[]
        for i,j in combinations(range(k),2):
            mask=(1<<i)|(1<<j)|(1<<k)
            if v[i]<v[j]<v[k]:ni.append(mask)
            if v[i]>v[j]>v[k]:nd.append(mask)
        if disjoint:
            if any(not a&b for a in ni for b in dec) or any(not a&b for a in inc for b in nd):
                return k+1
        elif (ni or inc) and (nd or dec):return k+1
        inc+=ni;dec+=nd
    return 0

def sig(v,disjoint,perm):
    return tuple(first(x[list(PERM)] if perm else x,disjoint) for x in (v[:12],v[12:]))
def daily(t,v):
    i=np.searchsorted(t,START)
    for tm in range(START,END,D):
        j=np.searchsorted(t,tm,side='right')
        if j>=24 and j>i and np.array_equal(t[j-24:j],np.arange(tm-23*H,tm+H,H)):
            yield tm,v[j-24:j]

def check():
    x=np.arange(1,73)*H
    assert list(daily(x,x))==[]
    assert first([0,2,1,6,3,5,4],True)==7
    assert first([0,3,2,6,1,5,4],True)==0
    assert first([0,3,2,6,1,5,4],False)>0
    assert first([0,2,1,6,3,5],True)==0
    for seq in permutations(range(7)):
        up=[];down=[]
        for i,j,k in combinations(range(7),3):
            s={i,j,k}
            if seq[i]<seq[j]<seq[k]:up.append(s)
            if seq[i]>seq[j]>seq[k]:down.append(s)
        ages=[max(a|b)+1 for a in up for b in down if not a&b]
        assert first(seq,True)==min(ages,default=0)
    h=START+np.arange(-24,25)*H
    a=list(daily(h,h))
    assert len(a)==2 and a[0][1][0]==START-23*H and a[0][1][-1]==START
    assert len(list(daily(np.delete(h,7),np.delete(h,7))))==1
    assert np.array_equal(list(daily(h[:25],h[:25]))[0][1],a[0][1])

if __name__=="__main__":
    check()
    t,a=read('H1',Path('input'),H)
    cap=int(np.searchsorted(t,END));t,a=t[:cap],a[:cap]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    ans={};hist={k:Counter() for k in ('disjoint','shared','permuted')}
    for tm,v in daily(t,a[:,3]):
        y=datetime.fromtimestamp(tm,timezone.utc).year
        row=ans.setdefault(y,Counter())
        ds,s,p=sig(v,True,False),sig(v,False,False),sig(v,True,True)
        assert ds==sig(v*2.,True,False)
        for k,r in zip(hist,(ds,s,p)):hist[k][r]+=1
        row.update({'n':1,'both':all(ds),'neither':not any(ds),'first_absent':not ds[0],
                    'second_absent':not ds[1],'diff_shared':ds!=s,'diff_permuted':ds!=p})
    print(json.dumps({'source_sha':pin,'years':ans,'masks':{k:len(v) for k,v in hist.items()}},sort_keys=True))
