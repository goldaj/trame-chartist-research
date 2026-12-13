from collections import defaultdict
from itertools import product

def step(armed,src,sgn):
    return (sgn==1,0) if src==0 else (False,int(armed and sgn==1))

def compact(full):
    return {f:(min(k),max(k)) for f,k in full.items()}

def run(a,b,initial,bounded=False,narrow=False):
    m={(0,0):initial}
    for i in range(len(a)+1):
        for j in range(len(b)+1):
            for src,seq,idx,ij in ((0,a,i,(i+1,j)),(1,b,j,(i,j+1))):
                if idx>=len(seq) or (narrow and abs(ij[0]-ij[1])>1):
                    continue
                out=m.setdefault(ij,{})
                for f,counts in m.get((i,j),{}).items():
                    ff,n=step(f,src,seq[idx])
                    if bounded:
                        lo,hi=counts
                        x,y=out.get(ff,(lo+n,hi+n))
                        out[ff]=(min(x,lo+n),max(y,hi+n))
                    else:
                        out.setdefault(ff,set()).update(k+n for k in counts)
    return m[len(a),len(b)]

for narrowed in (False,True):
    amb=holes=joins=0
    for a,b in product(product((-1,1),repeat=3),repeat=2):
        s=run(a,b,{False:{0}},narrow=narrowed)
        z=run(a,b,{False:(0,0)},bounded=True,narrow=narrowed)
        assert z==compact(s)
        vals=set().union(*s.values())
        amb+=len(vals)>1
        holes+=any(len(v)!=max(v)-min(v)+1 for v in s.values())
        for aa,bb in product(product((-1,1),repeat=2),repeat=2):
            s2=run(aa,bb,s,narrow=narrowed)
            z2=run(aa,bb,z,bounded=True,narrow=narrowed)
            assert z2==compact(s2)
            joins+=1
    print(narrowed,amb,holes,joins)
mask=lambda s:{int(v==1) for v in s}
assert compact({False:{0,2}})==compact({False:{0,1,2}})
assert max(mask({0,2}))==0 != max(mask({0,1,2}))
