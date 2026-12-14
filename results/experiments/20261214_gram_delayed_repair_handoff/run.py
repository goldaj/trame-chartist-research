from itertools import product
from collections import Counter
import json

def parse(w,lag):
    run=0;dec=[]
    for i in range(len(w)):
        j=i-lag
        if j>=0:
            s=w[j]
            if s<0:run=0
            elif s>0:run=min(2,run+1)
        dec.append(int(run==2))
    return tuple(dec)

def main():
    c=Counter();fixture=None
    for w in product((-1,0,1),repeat=8):
        out=[parse(w,d) for d in (0,1,2)]
        c["words"]+=1
        for d,p in enumerate(out):
            c[f"active_{d}"]+=sum(p)
            c[f"repairs_{d}"]+=sum(x>0 and y for x,y in zip(w,p))
            c[f"damages_{d}"]+=sum(x<0 and y for x,y in zip(w,p))
            for i in range(len(w)):
                assert parse(w[:i+1],d)==p[:i+1]
                late=w[:max(0,i-d+1)]+tuple(-z for z in w[max(0,i-d+1):])
                assert parse(late,d)[:i+1]==p[:i+1]
        c["changed_origin_lag01"]+=sum(u!=v for u,v in zip(out[0],out[1]))
        c["changed_origin_lag12"]+=sum(u!=v for u,v in zip(out[1],out[2]))
        if fixture is None and out[0]!=out[1]!=out[2]:
            fixture=dict(w=w,actions=out)
    print(json.dumps(dict(metrics=c,example=fixture),indent=2))
if __name__=="__main__":main()
