from itertools import product,combinations
from collections import Counter,defaultdict
import json
P=(1,-1,1); N=(-1,1,-1)

def scan(w):
    states={(0,0)}
    for k,x in enumerate(w,1):
        extra=set()
        for i,j in states:
            if i<3 and x==P[i]:extra.add((i+1,j))
            if j<3 and x==N[j]:extra.add((i,j+1))
        states |= extra
        if (3,3) in states:return k
    return 0

def witness(w,disjoint):
    p=[];n=[]
    for ijk in combinations(range(len(w)),3):
        q=tuple(w[i] for i in ijk)
        if q==P:p.append((set(ijk),ijk[-1]))
        if q==N:n.append((set(ijk),ijk[-1]))
    return min((1+max(t,u) for c,t in p for d,u in n if not disjoint or c.isdisjoint(d)),default=0)

def hist(w):
    p=n=0
    for i,x in enumerate(w,1):
        p+=x==1;n+=x==-1
        if min(p,n)>=3:return i
    return 0

def main():
    c=Counter(); groups=defaultdict(dict); h=Counter(); ex=None; strong=None
    for w in product((-1,0,1),repeat=8):
        s,l,r=scan(w),witness(w,False),hist(w)
        assert s==witness(w,True)
        assert not s or (max(l,r)<=s and min(l,r)>0 and scan(w[:s-1])==0)
        c["words"]+=1
        for key,z in (("tress",s),("share",l),("count",r)):c[key+"_close"]+=bool(z)
        c["share_earlier"]+=bool(s and l<s)
        c["count_earlier"]+=bool(s and r<s)
        c["joint_witness_no_tress"]+=bool(l and r and not s)
        if s:h[s]+=1
        z=tuple(x for x in w if x)
        g=(w.count(-1),w.count(1),z[:1],z[-1:],sum(x!=y for x,y in zip(z,z[1:])))
        groups[g].setdefault((s,l,r),w)
    for g,v in groups.items():
        if len({bool(k[0]) for k in v})>1:
            c["matched_groups_presence_diff"]+=1
            if ex is None:ex=[g,[(list(k),w) for k,w in v.items()]]
            for a,b in combinations(v,2):
                if a[1:]==b[1:] and min(a[1:])>0 and bool(a[0])!=bool(b[0]):
                    c["matched_groups_with_equal_witnesses"]+=1
                    if strong is None:strong=[g,(a,v[a]),(b,v[b])]
                    break
    print(json.dumps(dict(metrics=c,duration=h,collision=strong or ex),indent=2))
if __name__=="__main__":main()
