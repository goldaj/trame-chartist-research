from itertools import product,accumulate,combinations
from collections import defaultdict,Counter
import json
def direct(x):
    p=(0,*accumulate(x))
    return p[-1],min(p),max(p),max(p[i]-p[j] for i in range(len(p)) for j in range(i,len(p))),max(p[j]-p[i] for i in range(len(p)) for j in range(i,len(p)))
def add(A,B):
    a,l,h,d,u=A;e,m,g,f,v=B
    return a+e,min(l,a+m),max(h,a+g),max(d,f,h-a-m),max(u,v,a+g-l)
def build(w):
    n=len(w);T={}
    def f(l,r):
        if r-l==1:q=direct(w[l:r])
        else:
            m=(l+r)//2;q=add(f(l,m),f(m,r))
        T[l,r]=q
        return q
    f(0,n)
    return T
def locate(T,n,q,k,d):
    checks=0
    def f(l,r,p):
        nonlocal checks
        if l>=q:return None,p
        if r<=q:
            checks+=1
            z=add(p,T[l,r])
            if z[d]<k:return None,z
            if r-l==1:return r,p
        m=(l+r)//2
        hit,x=f(l,m,p)
        if hit is not None:return hit,x
        return f(m,r,x)
    v,_=f(0,n,(0,0,0,0,0))
    return v,checks
o=Counter();classes={};collision=None
for w in product((-1,0,1),repeat=8):
    T=build(w);z=direct(w)
    S=[direct(w[:i]) for i in range(1,9)]
    for d in (3,4):
        for k in (1,2,3):
            for q in range(1,9):
                hit=next((i for i in range(1,q+1) if S[i-1][d]>=k),None)
                v,c=locate(T,len(w),q,k,d)
                assert v==hit
                o['queries']+=1;o['index_nodes']+=c;o['linear_steps']+=hit or q
                o['index_fewer']+=c<(hit or q);o['index_more']+=c>(hit or q)
                if q==8:
                    o['full_queries']+=1;o['full_index_nodes']+=c;o['full_linear_steps']+=hit or q
                    f=(z,d,k)
                    if f in classes:
                        w0,t0=classes[f]
                        if t0!=hit and collision is None:collision=(w0,w,z,d,k,t0,hit)
                    else:classes[f]=(w,hit)
assert collision
print(json.dumps(dict(words=3**8,counters=dict(o),collision=collision,nodes_to_construct_each=15),indent=2))
