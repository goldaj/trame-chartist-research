from itertools import product
from collections import Counter
import json

ANCHOR=(-1,0,1)
ABSENT=(0,0)

def parse(o,a):
    sign=0
    for i,(x,y) in enumerate(zip(o,a),1):
        z=x-y
        if sign and abs(z)<=1:return (i,sign)
        if not sign and abs(z)>=2:sign=1 if z>0 else -1
    return ABSENT

def recurse(intervals,anchors):
    live={0};closed=set()
    for i,(u,v) in enumerate(zip(intervals,anchors),1):
        nxt=set()
        for s,z in product(live,{x-y for x in u for y in v}):
            if s and abs(z)<=1:closed.add((i,s))
            else:nxt.add(s or ((1 if z>0 else -1) if abs(z)>=2 else 0))
        live=nxt
    if live:closed.add(ABSENT)
    return closed

def main():
    out={}; motif=((-2,0),(-2,0),(-3,0),(0,0)); given=None; ex=None
    for length in range(1,5):
        n=Counter(fixtures=0,closures=0,gained=0,earlier=0,absent=0,opposite=0)
        for f in product(product(range(-3,4),range(2)),repeat=length):
            n["fixtures"]+=1
            iv=[range(c-r,c+r+1) for c,r in f]
            fixed=set().union(*(recurse(iv,[(a,)]*length) for a in ANCHOR))
            loose=recurse(iv,[ANCHOR]*length)
            assert fixed<=loose
            if len(fixed)!=1 or ABSENT in fixed:continue
            n["closures"]+=1
            k,d=next(iter(fixed))
            if len(loose)==1:continue
            n["gained"]+=1
            obs=list(product(*iv))
            assert fixed=={parse(o,(a,)*length) for o,a in product(obs,ANCHOR)}
            assert loose=={parse(o,asq) for o,asq in product(obs,product(ANCHOR,repeat=length))}
            n["earlier"]+=any(0<p<k for p,s in loose)
            n["absent"]+=ABSENT in loose
            n["opposite"]+=any(s==-d for p,s in loose)
            ex=ex or (f,sorted(fixed),sorted(loose))
            if f==motif:given={"shared":sorted(fixed),"moving":sorted(loose)}
        out[length]=n
    assert given and given["shared"]==[(4,-1)] and (2,-1) in given["moving"]
    print(json.dumps(dict(by_length=out,first=ex,constructed=given),indent=2))
if __name__=="__main__":main()
