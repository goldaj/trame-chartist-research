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
tot=Counter();groups={};by=Counter();samples={};plus_axis={};reduced=Counter()
for n in range(1,9):
    for w in product(range(4),repeat=n):
        r=first(w)
        if not r or r[0][0]!=n:continue
        k,p=r
        tot["primitive"]+=1;by[n]+=1
        if p!=ID:tot["nontrivial"]+=1
        assert p in (ID,(1,2,0),(2,0,1))
        assert first(w[::-1])[1]==inv(p)
        assert first(tuple(a^2 for a in w))[1]==inv(p)
        for z in range(4):assert first(w+(z,))==r
        assert block_color(w)==ID
        R=[]
        for z in w:
            h=z//2
            if R and R[-1]==h:R.pop()
            else:R.append(h)
        assert len(R)%4==0
        u=ID
        for h in R:
            u=(u[1],u[0],u[2]) if h==0 else (u[0],u[2],u[1])
        assert u==p
        reduced[len(R)]+=1
        plus_axis.setdefault((k,w[0]//2),set()).add(p)
        groups.setdefault(k,Counter())[p]+=1
        samples.setdefault(k,{}).setdefault(p,w)
collision=[k for k,v in groups.items() if len(v)>1]
tot["groups"]=len(groups);tot["collision_groups"]=len(collision)
tot['collision_groups_identity_vs_nontrivial']=sum(ID in groups[k] for k in collision)
tot['collision_groups_with_first_axis']=sum(len(s)>1 for s in plus_axis.values())
tot["words_in_collisions"]=sum(groups[k].total() for k in collision)
print(json.dumps(dict(counts=tot,by_length=by,reduced_length=reduced,minimum_collision_length=min((k[0] for k in collision),default=None),
                   fixture=dict(summary=collision[0],examples=[[p,w] for p,w in samples[collision[0]].items()]) if collision else None),indent=2))
