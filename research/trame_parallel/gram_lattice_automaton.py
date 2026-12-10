"""Finite-state exact representation of the primitivity stop rule."""
from itertools import product
from random import Random
import json
from research.trame_parallel.gram_latticegate import cuts,det

P=(2,3,5)
A=tuple(product(range(-2,3),repeat=2))
S=(None,)*3
T=(0,)*3
def advance(s,v):
    out=[]
    for p,r in zip(P,s):
        x,y=(i%p for i in v)
        if r==0 or (x,y)==(0,0):out.append(r);continue
        u=(1,(y*pow(x,-1,p))%p) if x else (0,1)
        out.append(u if r is None else (r if r==u else 0))
    return tuple(out)
def build():
    index={S:0};states=[S];table=[]
    for s in states:
        row=[]
        for v in A:
            y=advance(s,v)
            if y not in index:index[y]=len(states);states.append(y)
            row.append(index[y])
        table.append(row)
    marks=[int(s==T) for s in states];labels=marks
    while True:
        ids={};z=[]
        for b,row in zip(marks,table):
            k=(b,*(labels[i] for i in row));z.append(ids.setdefault(k,len(ids)))
        if z==labels:break
        labels=z
    return states,table,labels
def main():
    dets=sorted({abs(det(x,y)) for x in A for y in A});assert dets==[0,1,2,3,4,5,6,8]
    witnesses={2:((2,0),(0,1)),3:((2,1),(1,2)),5:((2,1),(-1,2))}
    for p,w in witnesses.items():
        z=advance(advance(S,w[0]),w[1])
        assert z[P.index(p)]!=0 and all(r==0 for q,r in zip(P,z) if q!=p)
    st,t,labels=build();idx={a:i for i,a in enumerate(A)};qend=labels[st.index(T)]
    reps={k:i for i,k in enumerate(labels)};q={k:[labels[j] for j in t[i]] for k,i in reps.items()}
    for k,i in enumerate(labels):assert q[i]==[labels[j] for j in t[k]]
    rng=Random(20261210)
    words=(product(A,repeat=3),(tuple(rng.choice(A) for _ in range(8)) for __ in range(1024)))
    count=0
    for part in words:
        for w in part:
            x=labels[0];hit=0
            for i,v in enumerate(w,1):
                x=q[x][idx[v]]
                if not hit and x==qend:hit=i
            assert hit==cuts(w)[0];count+=1
    print(json.dumps(dict(words=count,raw_states=len(st),min_states=len(q),alphabet=len(A),dets=dets,witnesses=witnesses),indent=2,sort_keys=True))
if __name__=="__main__":main()
