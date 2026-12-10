"""When is a one-step deforming alignment enough?"""
from itertools import product
from collections import Counter
import json

def distance(a,b,band):
    n=len(a)
    inf=4*n+1
    row=[j if j<=band else inf for j in range(n+1)]
    s=[]
    for i,x in enumerate(a,1):
        col=[inf]*(n+1)
        if i<=band:col[0]=i
        for j in range(max(1,i-band),min(n,i+band)+1):
            col[j]=min(row[j]+1,col[j-1]+1,row[j-1]+int(x!=b[j-1]))
        s.append(col[i]);row=col
    return tuple(s)

def first(a,b,band):
    s=distance(a,b,band)
    mism=0
    for i,(x,y,e) in enumerate(zip(a,b,s),1):
        mism+=x!=y
        if i>=4 and e<mism:return i
    return 0

def audit():
    c=Counter();examples={}
    ws=list(product((-1,1),repeat=7))
    for a in ws:
        for b in ws:
            l,w=first(a,b,1),first(a,b,7)
            assert not l or 0<w<=l
            if l==w:k="same_closed" if l else "same_open"
            else:k="unrestricted_only" if not l else "unrestricted_earlier"
            c[k]+=1;examples.setdefault(k,(a,b,l,w))
            if w:
                assert first(a[:w],b[:w],7)==w
    assert c["unrestricted_only"] and c["same_closed"]
    return dict(pairs=len(ws)**2,counts=c,
        witnesses={k:examples[k] for k in ("unrestricted_only","unrestricted_earlier") if k in examples})
if __name__=="__main__":
    print(json.dumps(audit(),sort_keys=True,indent=2))
