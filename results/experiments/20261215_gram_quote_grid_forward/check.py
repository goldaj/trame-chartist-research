from itertools import product
from collections import Counter
import json

def back(Z,k,s):
    M=[set(p) for p in Z]
    for i in range(len(M)-2,-1,-1):
        M[i]={p for p in M[i] if any(abs(q-p)<=s for q in M[i+1])}
    active={(x,x) for x in M[0]}; Found=set()
    for i,O in enumerate(M[1:],2):
        N=set()
        for a,p in active:
            for x in O:
                if abs(x-p)>s:continue
                if abs(x-a)>=k:Found.add((i,1 if x>a else -1))
                else:N.add((a,x))
        active=N
    return Found|({(0,0)} if active else set())

def run(Z,k,s):
    a={x:{x} for x in Z[0]};E={};caps=[({(0,0)},0,0)];ops=0
    for i,P in enumerate(Z[1:],2):
        A={};F={}
        for x in P:
            for q in range(x-s,x+s+1):
                for b in a.get(q,()):
                    ops+=1
                    if abs(x-b)<k:A.setdefault(x,set()).add(b)
                    else:F[x]=F.get(x,0)|(1<<(2*(i-2)+int(x>b)))
                old=E.get(q,0)
                if old:ops+=1;F[x]=F.get(x,0)|old
        mask=0
        for v in F.values():mask|=v
        out={(j//2+2,1 if j%2 else -1) for j in range(2*(i-1)) if mask>>j&1}
        if A:out.add((0,0))
        caps.append((out,max((v.bit_length() for v in F.values()),default=0),sum(v.bit_count() for v in F.values())))
        a,E=A,F
    return caps,ops

assert [v[0] for v in run([(0,),(1,),(2,),(3,)],2,1)[0]]==[{(0,0)},{(0,0)},{(3,1)},{(3,1)}]
assert [v[0] for v in run([(0,),(1,),(2,),(-2,)],2,1)[0]]==[{(0,0)},{(0,0)},{(3,1)},set()]
C=Counter();ex={}
for q in product((-1,0,1),repeat=6):
 for gap in (False,True):
    Z=[tuple(range(x-1,x+2)) for x in q]
    if gap:Z[2]=tuple(range(-2,3))
    for k,s in product((2,3),(0,1,2)):
        a,ops=run(Z,k,s);key=f'{k}_{s}_{int(gap)}'
        C['transitions']+=ops
        first=None
        for i,(ev,bits,num) in enumerate(a,1):
            C['queries']+=1
            assert back(Z[:i],k,s)==ev
            C['max_bits']=max(C['max_bits'],bits); C['max_positions_events']=max(C['max_positions_events'],num)
            if ev and (0,0) not in ev and len(ev)==1 and first is None:first=(i,ev)
            if first is not None:
                assert ev in (first[1],set())
        if first and first[0]<len(Z):
            C[key+'_early']+=1
            if not a[-1][0]:
                C[key+'_later_conflict']+=1
                ex.setdefault(key,dict(word=q,early=first[0],value=sorted(first[1])))
print(json.dumps(dict(words=729,stats=C,examples=ex),indent=2))
