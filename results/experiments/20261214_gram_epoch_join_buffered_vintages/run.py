from itertools import permutations
from collections import Counter
import json

OPEN=("open","B",0)
MESSAGES=(OPEN,("x","B",1),("x","B",2),("y","B",1),("y","B",2),("y","A",2))
def causal(w,buffer):
    V={};active=False;states=[]
    for f,e,r in w:
        if f=="open": active=True
        elif e=="B" and (active or buffer):V[f]=max(V.get(f,0),r)
        states.append(tuple(V[k] for k in ("x","y")) if active and len(V)==2 else None)
    return states
def carry(w):
    V={"x":("A",1),"y":("A",1)};a=False;S=[]
    for f,e,r in w:
        if f=="open":a=True
        else:V[f]=(e,r)
        S.append(tuple(V[k] for k in ("x","y")) if a else None)
    return S
def main():
    c=Counter();fixture=None
    for p in permutations(MESSAGES):
        c["orders"]+=1
        exact=causal(p,True);drop=causal(p,False);bad=carry(p)
        k=next(i for i,v in enumerate(exact) if v is not None)
        assert k==max(p.index(OPEN),min(i for i,m in enumerate(p) if m[:2]==("x","B")),min(i for i,m in enumerate(p) if m[:2]==("y","B")))
        assert exact[-1]==(2,2)
        for i in range(len(p)):
            assert causal(p[:i+1],True)==exact[:i+1]
            if exact[i]:
                assert exact[i]==tuple(max(r for f,e,r in p[:i+1] if f==field and e=="B") for field in ("x","y"))
        invalid=any(v and any(e!="B" for e,_ in v) for v in bad)
        c["carry_contaminated"]+=invalid
        c["carry_wrong_final"]+=bad[-1]!=(("B",2),("B",2))
        c["drop_no_token"]+=drop[-1] is None
        c["drop_older_final"]+=drop[-1] is not None and drop[-1]!=(2,2)
        c["drop_later"]+=drop[-1] is not None and drop[k] is None
        if invalid and drop[-1] is None and fixture is None:fixture=dict(messages=p,correct=exact,carry=bad,discard=drop)
    print(json.dumps(dict(metrics=c,example=fixture),indent=2))
if __name__=="__main__":main()
