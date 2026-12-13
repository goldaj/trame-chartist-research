from itertools import product
from collections import Counter
import json
SYM=((1,0),(-1,0),(0,1),(0,-1))
ID=(0,1,2)
def first(w):
    x=y=s=changes=0;p=ID;prev=None;cnt=[0]*4
    for i,k in enumerate(w,1):
        a,b=SYM[k];s+=x*b-y*a;x+=a;y+=b
        ax=k//2;changes+=int(prev is not None and ax!=prev);prev=ax;cnt[k]+=1
        p=(p[1],p[0],p[2]) if ax==0 else (p[0],p[2],p[1])
        if (x,y)==(0,0):return (i,tuple(cnt),s,changes),p
    return None
def inv(p):return tuple(p.index(i) for i in range(3))
def block_color(w):
    p=ID
    for k in sorted(w):
        p=(p[1],p[0],p[2]) if k<2 else (p[0],p[2],p[1])
    return p

def vertices(w):
    x=y=0;z=[(x,y)]
    for k in w:
        a,b=SYM[k];x+=a;y+=b;z.append((x,y))
    return z
def canonical(w):
    cand=[]
    for j in range(len(w)):
        s=w[j:]+w[:j];r=first(s)
        if r and r[0][0]==len(w):cand.append((s,r[1]))
    return min(cand)
all_out=Counter();simple_out=Counter();summary=Counter()
for n in range(2,9,2):
    for w in product(range(4),repeat=n):
        r=first(w)
        if not r or r[0][0]!=n:continue
        simple=len(set(vertices(w)[:-1]))==n
        pools=[all_out]+([simple_out] if simple else [])
        for c in pools:c["words"]+=1
        can=canonical(w)
        changed=False
        fo=r[1]
        for j in range(1,n):
            v=w[j:]+w[:j];z=first(v)
            for c in pools:c["rotations"]+=1
            if z[0][0]!=n:
                assert not simple
                for c in pools:c["earlier_close"]+=1
                continue
            assert z[0][:3]==r[0][:3] # duration, counts, area; changes of axis uses the open seam
            assert (z[1]==ID)==(fo==ID)
            assert z[1]==(inv(fo) if j%2 else fo)
            assert canonical(v)==can
            for c in pools:
                c["phase_flip"]+=int(z[1]!=fo)
                c["nonidentical_rotation"]+=int(v!=w)
                c["cycle_rotation"]+=int(fo!=ID)
                c["axis_changes_changed"]+=int(z[0][3]!=r[0][3])
            changed |= z[1]!=fo
        for c in pools:c["words_with_phase_flip"]+=int(changed)
        summary[str(n)]+=1
print(json.dumps(dict(all=all_out,simple=simple_out,within_length=summary),indent=2))
