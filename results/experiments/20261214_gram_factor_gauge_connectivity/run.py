from itertools import product
import json

EDGES=[(i,j) for i in range(2) for j in range(2,5)]
ASSIGN=list(product((-1,1),repeat=5))

def infer(edges):
    adj=[[] for _ in range(5)]
    for (i,j),sign in edges.items():
        adj[i].append((j,sign))
        adj[j].append((i,sign))
    states={}
    for i in range(5):
        if i in states: continue
        states[i]=(i,1)
        pending=[i]
        while pending:
            j=pending.pop()
            for k,sign in adj[j]:
                s=i,states[j][1]*sign
                if k not in states:
                    states[k]=s
                    pending.append(k)
                elif states[k]!=s:
                    return None
    return {e:states[e[0]][1]*states[e[1]][1] for e in EDGES if states[e[0]][0]==states[e[1]][0]}

def run():
    count=dict(consistent=0,rejected=0,unseen_pairs=0,certified=0,false_cert_seen_endpoints=0)
    for word in product((0,-1,1),repeat=6):
        obs={e:s for e,s in zip(EDGES,word) if s}
        states=[v for v in ASSIGN if all(v[i]*v[j]==s for (i,j),s in obs.items())]
        pred=infer(obs)
        assert bool(states)==(pred is not None)
        if not states:
            count['rejected']+=1
            continue
        count['consistent']+=1
        seen={i for e in obs for i in e}
        for e in EDGES:
            i,j=e
            signs={a[i]*a[j] for a in states}
            assert pred.get(e)==(next(iter(signs)) if len(signs)==1 else None)
            if e not in obs:
                count['unseen_pairs']+=1
                count['certified']+=int(e in pred)
                count['false_cert_seen_endpoints']+=int(i in seen and j in seen and e not in pred)
    a={(0,2):1,(1,3):-1}
    before=infer(a)
    after=infer({**a,(1,2):1})
    assert (0,3) not in before and after[(0,3)]==-1
    assert all(after[e]==s for e,s in before.items())
    assert infer({**a,(1,2):1,(0,3):1}) is None
    return count
if __name__=="__main__":
    print(json.dumps(run(),indent=2))
