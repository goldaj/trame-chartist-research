from itertools import product
from collections import Counter,deque
import json
def parse(x,t,fifo,ratio):
    open_=deque()
    p=0; last=None
    for j,(d,i) in enumerate(zip(x,t)):
        q=p+d
        if abs(q)>abs(p):open_.append(i)
        elif abs(q)<abs(p):
            k=open_.popleft() if fifo else open_.pop()
            if last:
                a,b=last
                ds=i-k,b-a
                if k<b and (not ratio or max(ds)>=2*min(ds)):
                    return j+1, 1 if p>0 else -1
            last=(k,i) if open_ else None
        p=q
    return None

ts=tuple(range(8))
warps=[tuple(t+int(t>i) for t in ts) for i in range(7)]
C={k:Counter() for k in ('FIFO','LIFO','joint')}
for x in product((-1,0,1),repeat=8):
    pairs=[]
    for fifo,k in ((True,'FIFO'),(False,'LIFO')):
        ref=parse(x,ts,fifo,True)
        W=[parse(x,t,fifo,True) for t in warps]
        w=(ref is not None and all(ref==z for z in W))
        simple=parse(x,ts,fifo,False)
        assert all(simple==parse(x,t,fifo,False) for t in warps)
        assert ref==parse(x,tuple(3+2*t for t in ts),fifo,True)
        if ref:
            at=ref[0]
            prefix_cert=all(parse(x[:at],t[:at],fifo,True)==ref for t in warps)
            assert prefix_cert==w
        c=C[k];c['n']+=1;c['initial']+=bool(ref);c['stable_initial']+=w
        c['changed_initial']+=ref is not None and not w
        c['vanish_somewhere']+=ref is not None and any(z is None for z in W)
        c['created_somewhere']+=ref is None and any(z is not None for z in W)
        c['date_changes_somewhere']+=ref is not None and any(z is not None and z[0]!=ref[0] for z in W)
        c['sign_changes_somewhere']+=ref is not None and any(z is not None and z[1]!=ref[1] for z in W)
        pairs.append((ref,w))
    (p,s),(q,t)=pairs
    joint=C['joint']
    joint['both_initial']+=bool(p and q)
    joint['both_initial_different_dates']+=bool(p and q and p[0]!=q[0])
    joint['both_stable']+=s and t
    joint['both_stable_different_dates']+=s and t and p[0]!=q[0]
print(json.dumps(C,indent=2))
