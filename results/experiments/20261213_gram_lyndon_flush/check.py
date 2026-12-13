from itertools import product

def lyndon(x):
    out=[];i=0
    while i<len(x):
        j=i+1;k=i
        while j<len(x) and x[k]<=x[j]:
            k=i if x[k]<x[j] else k+1
            j+=1
        while i<=k:
            out.append(x[i:i+j-k])
            i+=j-k
    return tuple(out)
def oracle(x):
    out=[]
    for mask in range(1<<(len(x)-1)):
        indices=[0]+[k+1 for k in range(len(x)-1) if mask>>k&1]+[len(x)]
        z=tuple(x[a:b] for a,b in zip(indices,indices[1:]))
        if any(a<b for a,b in zip(z,z[1:])):continue
        if all(all(w<w[k:]+w[:k] for k in range(1,len(w))) for w in z):
            out.append(z)
    assert len(out)==1
    return out[0]
def borders(z):
    pos=0;out=set()
    for w in z:
        pos+=len(w);out.add(pos)
    return out
N=0;internal=0;extensions=0;zero_bad=0;example=None
for x in product(range(3),repeat=7):
    n=len(x);f=lyndon(x);assert f==oracle(x)
    b=borders(f)-{n}
    losses=[b-borders(lyndon(x+(s,))) for s in range(3)]
    internal+=any(losses); extensions+=sum(bool(v) for v in losses)
    bad=False
    for s in product(range(3),repeat=2):
        N+=1
        q=lyndon(x+(-1,)+s)
        assert q[:len(f)]==f
        t=lyndon(x+(0,)+s)
        if t[:len(f)]!=f:
            bad=True
            if example is None:example=(x,s,f,t)
    zero_bad+=bad
print(N,internal,extensions,zero_bad,example)
