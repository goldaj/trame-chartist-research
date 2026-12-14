from itertools import product
from collections import Counter
import json
A=(-1,0,1)
none=(0,0)

def parse(o,a,b):
    s=0
    for i,(x,y) in enumerate(zip(o,a),1):
        z=x-y
        if s and abs(z)<=b:return (i,s)
        if not s and abs(z)>=2:s=(z>0)-(z<0)
    return none

def paths(I,b):
    rows=[range(c-r,c+r+1) for c,r in I]
    obs=list(product(*rows))
    fixed={parse(o,(a,)*len(I),b) for o,a in product(obs,A)}
    loose={parse(o,a,b) for o,a in product(obs,product(A,repeat=len(I)))}
    assert fixed<=loose
    if len(fixed)==1 and none not in fixed:
        k,d=next(iter(fixed))
        assert all(abs(x-y)<=b for x,y in product(rows[k-1],A))
    return fixed,loose

def main():
    n=[Counter(),Counter()];e={}; delta=0
    for I in product(product(range(-3,4),range(2)),repeat=3):
        frames=[paths(I,b) for b in (0,1)]
        delta+=frames[0][0]!=frames[1][0]
        for b,(f,l) in enumerate(frames):
            c=n[b];c["fixtures"]+=1;c["strict"]+=f!=l
            c["ambiguous"]+=len(f)>1
            if len(f)==1:
                kind="absence" if none in f else "closure"
                c[kind]+=1
                c["gained_"+kind]+=len(l)>1
                e.setdefault(f"{b}:{kind}:{len(l)>1}",[I,sorted(f),sorted(l)])
    assert n[0]==Counter(fixtures=2744,strict=756,ambiguous=2024,absence=720,gained_absence=160)
    print(json.dumps({"bands":n,"changed_sets":delta,"examples":e},indent=2))
if __name__=="__main__":main()
