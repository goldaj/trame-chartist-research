from itertools import product
from collections import Counter
import json

ANCHOR=(-1,0,1)
ABSENT=(0,0)

def parse(o,a):
    sign=0
    for i,(x,y) in enumerate(zip(o,a),1):
        z=x-y
        if sign and z==0:return (i,sign)
        if not sign and abs(z)>=2:sign=1 if z>0 else -1
    return ABSENT

def recurse(intervals,anchors):
    live={0};closed=set()
    for i,(u,v) in enumerate(zip(intervals,anchors),1):
        nxt=set()
        for s,z in product(live,{x-y for x in u for y in v}):
            if s and z==0:closed.add((i,s))
            else:nxt.add(s or ((1 if z>0 else -1) if abs(z)>=2 else 0))
        live=nxt
    if live:closed.add(ABSENT)
    return closed

def main():
    out=Counter(); examples={}
    for f in product(product(range(-3,4),range(2)),repeat=3):
        iv=[range(c-r,c+r+1) for c,r in f]
        ind=[ANCHOR]*len(iv)
        fixed=set().union(*(recurse(iv,[(a,)]*3) for a in ANCHOR))
        loose=recurse(iv,ind)
        obs=list(product(*iv))
        assert fixed=={parse(o,(a,)*3) for o,a in product(obs,ANCHOR)}
        assert loose=={parse(o,a) for o,a in product(obs,product(ANCHOR,repeat=3))}
        assert fixed<=loose
        out["fixtures"]+=1
        if fixed!=loose:out["strict"]+=1
        if len(fixed)==1 and len(loose)>1:
            kind="closure" if ABSENT not in fixed else "absence"
            out["unique_"+kind]+=1
            examples.setdefault(kind,{"centers_radii":f,"fixed":sorted(fixed),"loose":sorted(loose)})
        if len(fixed)>1:out["ambiguous_shared"]+=1
    print(json.dumps({"counts":out,"examples":examples},indent=2))
if __name__=="__main__":main()
