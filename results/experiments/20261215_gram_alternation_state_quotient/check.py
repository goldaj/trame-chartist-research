from itertools import product,combinations
from collections import deque,Counter
import json
A=(-1,1);start=(0,0,0,0,0)
def step(s,x,mode):
    n,b,first,last,k=s
    n+=1;b+=x;first=first or x
    k=min(2,k+int(last and last!=x))
    reason='return' if mode=='adaptive' and k==2 and b==0 else 'limit' if n==8 else None
    if reason:return (n,first,(b>0)-(b<0),reason),start
    return None,(n,b,first,x,k)
def graph(mode):
    words={start:()}; Q=deque([start]);E={}
    while Q:
        s=Q.popleft()
        for x in A:
            y,t=step(s,x,mode);E[s,x]=y,t
            if t not in words:
                words[t]=words[s]+(x,);Q.append(t)
    return words,E
def quotient(S,E):
    old={s:0 for s in S};hist=[1]
    while True:
        groups={};now={}
        for s in S:
            k=tuple((E[s,x][0],old[E[s,x][1]]) for x in A)
            now[s]=groups.setdefault(k,len(groups))
        hist.append(len(groups))
        if now==old:return now,hist
        old=now
def distinguish(a,b,E):
    q=deque([(a,b,())]);seen={(a,b)}
    while q:
        a,b,w=q.popleft()
        for x in A:
            u,p=E[a,x];v,r=E[b,x]
            if u!=v:return w+(x,)
            if (p,r) not in seen:
                seen.add((p,r));q.append((p,r,w+(x,)))
    return None
def sample(s,w,E):
    out=[]
    for x in w:
        y,s=E[s,x];out.append(y)
    return out,s
out={}
for mode in ('adaptive','fixed'):
    S,E=graph(mode);P,h=quotient(S,E)
    F={}
    for s,k in P.items():
        for x in A:
            y,t=E[s,x]; edge=(y,P[t])
            F.setdefault((k,x),edge);assert F[k,x]==edge
    counts=Counter()
    for i,j in combinations(range(len(set(P.values()))),2):
        u=distinguish(i,j,F);assert u is not None
        counts[len(u)]+=1
    for word in product(A,repeat=13):
        a,b=sample(start,word,E);c,d=sample(P[start],word,F)
        assert a==c and d==P[b]
    found=None
    for i,j in combinations(S,2):
        if i[:2]==j[:2] and P[i]!=P[j]:
            u=distinguish(i,j,E)
            assert u is not None
            if found is None or len(u)<len(found['suffix']):
                found=dict(prefix_a=S[i],prefix_b=S[j],suffix=u,out_a=sample(i,u,E)[0],out_b=sample(j,u,E)[0])
    out[mode]=dict(states=len(S),quotient=len(set(P.values())),coarse_age_net=len(set(s[:2] for s in S)),
                   refinement=h,distinguishing_suffix_lengths=counts,verified_words=2**13,collision=found)
print(json.dumps(out,indent=2))
