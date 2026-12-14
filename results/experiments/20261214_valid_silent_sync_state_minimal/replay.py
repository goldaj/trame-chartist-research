from collections import Counter,deque
from itertools import combinations
import json
A=(-1,0,1); DEAD=None

def move(x,a):
    return min(4,max(0,x+a)) if a else x+(x<2)-(x>2)
def step(s,a):
    if s is DEAD:return s
    u,v=(move(x,a) for x in s)
    return DEAD if u==v else (u,v)

def witnesses(u,v):
    q=deque([(u,v,())]);seen={(u,v)}
    while q:
        x,y,w=q.popleft()
        if (x is DEAD)!=(y is DEAD):return w
        for a in A:
            r,s=step(x,a),step(y,a)
            if (r,s) not in seen:
                seen.add((r,s));q.append((r,s,w+(a,)))
    return None

def main():
    first={(0,4):()};q=deque(first)
    while q:
        s=q.popleft()
        for a in A:
            t=step(s,a)
            if t not in first:first[t]=first[s]+(a,);q.append(t)
    keys=list(first);part={x:int(x is DEAD) for x in keys};seq=[len(set(part.values()))]
    while True:
        id={};p={}
        for x in keys:
            k=(part[x],*(part[step(x,a)] for a in A))
            p[x]=id.setdefault(k,len(id))
        if len(id)==seq[-1]:break
        seq.append(len(id));part=p
    n=Counter(); widths=Counter(); example=None; worst=None
    for u,v in combinations(keys,2):
        w=witnesses(u,v)
        assert (w is None)==(part[u]==part[v])
        if w is None:continue
        n[len(w)]+=1
        if worst is None or len(w)>len(worst[-1]):worst=(u,v,w)
        if u is not DEAD and v is not DEAD and u[1]-u[0]==v[1]-v[0]:
            widths[len(w)]+=1
            if example is None or len(w)<len(example[-1]):example=(u,v,w)
    print(json.dumps(dict(states=[[x,first[x]] for x in keys],refinement=seq,pairs=n,equal_width_pairs=widths,example=example,worst=worst),indent=2))
if __name__=="__main__":main()
