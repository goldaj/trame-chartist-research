import runpy,sys,json
import numpy as np
from collections import Counter
g=runpy.run_path(sys.argv[1])
bits,sym,o,base,y,ev,t0=[g[k] for k in ("bits","sym","o","base","y","ev","t0")]
path=[(0,0)];ln={}
for i,s in enumerate(bits):
    if s is None:
        path=[(0,0)];z=2
    elif s==(0,0):z=2
    else:
        p=tuple(a+b for a,b in zip(path[-1],s))
        if p in path:
            k=path.index(p);seq=path[k:]+[p]
            area=sum(a*d-b*c for (a,b),(c,d) in zip(seq,seq[1:]))
            path=path[:k+1]
            z=(area>0)-(area<0)
            if z:ln[t0[i+24]]=len(seq)-1
        else:
            path=(path+[p])[-24:];z=2
    assert z==sym[i]
l=np.array([ln.get(i,0) for i in o])
def stats(mask):
    f=ev&mask&(base!=y);z=np.where(f,y,base)
    ba=lambda q: float((np.mean(q[ev&y])+np.mean(~q[ev&~y]))/2)
    return dict(n=int(sum(ev&mask)),floor=ba(base),ceil=ba(z),
                repaired_up=int(sum(f&y)),repaired_down=int(sum(f&~y)))
print(json.dumps(dict(n=int(ev.sum()),hist={int(k):v for k,v in sorted(Counter(l[ev]).items())},
    long=stats(l>=6),oriented=stats(l>0)),sort_keys=True))
