"""Finite-state quotient for the PERSPECTRUM closure only."""
from itertools import product
import json
from research.trame_parallel import gram_perspectrum as ref

ABC="ABC"
START=(0,)*6
DONE=(3,)*6

def advance(state,c):
    return tuple(i+int(i<3 and word[i]==c) for word,i in zip(ref.PERMS,state,strict=True))

def reachable():
    states=[START]; seen={START:0};edges=[]
    for state in states:
        row=[]
        for c in ABC:
            v=advance(state,c)
            if v not in seen:
                seen[v]=len(states);states.append(v)
            row.append(seen[v])
        edges.append(tuple(row))
    return states,edges

def minimize(states,edges):
    q=[int(s==DONE) for s in states];history=[len(set(q))]
    while True:
        d={}
        n=[d.setdefault((q[i],*(q[j] for j in row)),len(d)) for i,row in enumerate(edges)]
        if len(d)==history[-1]:
            break
        q=n;history.append(len(d))
    rows={}
    for i,r in enumerate(edges):
        step=tuple(q[j] for j in r)
        assert rows.setdefault(q[i],step)==step
    return q,rows,history

def fast(word,rows,start,done):
    u=start
    for i,c in enumerate(word,1):
        u=rows[u][ord(c)-65]
        if u==done:return i
    return 0

def main():
    states,edges=reachable();q,rows,hist=minimize(states,edges)
    done=q[states.index(DONE)];start=q[0]
    assert set(rows[done])=={done}
    assert [i for i,v in enumerate(q) if v==done]==[states.index(DONE)]
    no=0
    for seq in product(ABC,repeat=10):
        assert fast(seq,rows,start,done)==ref.scan(seq)
        no+=1
    print(json.dumps(dict(theoretical_states=4**6,reachable=len(states),minimal=len(rows),start=start,done=done,
                          refinement=hist,checked_words=no,transitions=rows),indent=2,sort_keys=True))

if __name__=="__main__":
    main()
