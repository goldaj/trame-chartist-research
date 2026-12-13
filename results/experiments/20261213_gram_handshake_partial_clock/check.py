from itertools import product,combinations

def step(st,src,v):
    armed,k=st
    if src==0:
        return v==1,k
    return False,k+int(armed and v==1)

def path(seq,init=(False,0)):
    for src,v in seq:
        init=step(init,src,v)
    return init

def dp(a,b,initial={(False,0)}):
    mem={(0,0):set(initial)}
    for i in range(len(a)+1):
        for j in range(len(b)+1):
            s=mem[i,j]
            if i<len(a):
                mem.setdefault((i+1,j),set()).update(step(x,0,a[i]) for x in s)
            if j<len(b):
                mem.setdefault((i,j+1),set()).update(step(x,1,b[j]) for x in s)
    return mem[len(a),len(b)]

def interleave(a,b):
    for slots in combinations(range(len(a)+len(b)),len(a)):
        ia=iter(a); ib=iter(b)
        yield [(0,next(ia)) if i in slots else (1,next(ib))
               for i in range(len(a)+len(b))]

amb=up=miss=0
example=None
for a,b in product(product((-1,1),repeat=3),repeat=2):
    possible=dp(a,b)
    paths=list(interleave(a,b))
    assert len({sum(v for _,v in w) for w in paths})==1
    assert possible=={path(w) for w in paths}
    counts={k for _,k in possible}
    a_first=path([(0,v) for v in a]+[(1,v) for v in b])[1]
    b_first=path([(1,v) for v in b]+[(0,v) for v in a])[1]
    amb+=len(counts)>1
    up+=a_first!=b_first
    miss+=max(a_first,b_first)<max(counts)
    if max(a_first,b_first)<max(counts) and example is None:
        example=(a,b,a_first,b_first,sorted(counts))
    for aa,bb in product(product((-1,1),repeat=2),repeat=2):
        assert dp(aa,bb,possible)=={path(w,x) for x in possible for w in interleave(aa,bb)}
print(amb,up,miss,example)
