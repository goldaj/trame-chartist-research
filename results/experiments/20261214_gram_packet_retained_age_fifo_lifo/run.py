from itertools import product, accumulate
from collections import Counter, defaultdict
from fractions import Fraction
import json

def alive(w,fifo):
    u=[]
    states=[]
    for i,z in enumerate(w,1):
        if z:
            if u and u[0][1]!=z:u.pop(0 if fifo else -1)
            else:u.append((i,z))
        states.append(tuple(u))
    return states

def main():
    stats=Counter(); group=defaultdict(dict); max_gap=Fraction(0)
    for w in product((-1,0,1),repeat=8):
        f,l=alive(w,True),alive(w,False)
        fs,ls=f[-1],l[-1]
        z=0;ss=list(accumulate(w)); n=len(w)
        stats['n']+=1
        for k,(a,b,bal) in enumerate(zip(f,l,ss),1):
            if bal==0:z=k
            m=abs(bal);s=(bal>0)-(bal<0)
            exact=[j for j in range(z+1,k+1) if w[j-1]==s][-m:] if m else []
            assert [i for i,_ in a]==exact
            assert len(a)==len(b)==m
            assert all(p==q==s and i>=j for (i,p),(j,q) in zip(a,b))
            assert alive(w[:k],True)[-1]==a and alive(w[:k],False)[-1]==b
        for mode,seq in ((True,fs),(False,ls)):
            assert alive(tuple(-q for q in w),mode)[-1]==tuple((i,-q) for i,q in seq)
        if not fs: continue
        stats['nonzero_net']+=1
        gap=Fraction(sum(i-j for (i,_),(j,_) in zip(fs,ls)),len(fs))
        stats['age_difference']+=gap>0
        max_gap=max(max_gap,gap)
        bag=tuple(w.count(q) for q in (-1,0,1))
        key=(n,bag,ss[-1],z,fs[-1][1],n-fs[-1][0])
        group[key].setdefault(gap,w)
    stats['witness_classes']=len(group)
    mixed=[d for d in group.values() if len(d)>1]
    stats['witness_mixed']=len(mixed)
    fixture=[dict(gap=str(k),word=w) for k,w in list(mixed[0].items())[:2]] if mixed else []
    print(json.dumps(dict(metrics=dict(stats),max_gap=str(max_gap),fixture=fixture),indent=2))
if __name__=="__main__":main()
