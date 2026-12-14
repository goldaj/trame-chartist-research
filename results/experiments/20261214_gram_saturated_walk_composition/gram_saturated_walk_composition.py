from itertools import product
import json

K=4
def clip(x,a=0,b=K):return min(b,max(a,x))
def flow(w,x):
    for a in w:x=clip(x+a)
    return x
def token(w):return sum(w),flow(w,0),flow(w,K)
def apply(z,x):return clip(x+z[0],z[1],z[2])
def merge(a,b):return a[0]+b[0],apply(b,a[1]),apply(b,a[2])

def main():
    n=0;z=0;d={};coll=None;bad=set()
    for w in product((-1,0,1),repeat=8):
        A=token(w)
        n+=1
        for x in range(K+1):
            assert apply(A,x)==flow(w,x)
        for k in range(len(w)+1):
            B=merge(token(w[:k]),token(w[k:]))
            assert A==B
            z+=1
        hit=next((k for k in range(1,len(w)+1) if flow(w[:k],0)==flow(w[:k],K)),None)
        key=(A,w.count(-1),w.count(0),w.count(1))
        if key in d and hit!=d[key][0]:
            bad.add(key)
            if coll is None:coll=dict(a=d[key],b=(hit,w),token=A)
        d.setdefault(key,(hit,w))
    return dict(words=n,state_checks=n*(K+1),merges=z,histogram_token_groups=len(d),ambiguous_time_groups=len(bad),fixture=coll)
if __name__=='__main__':print(json.dumps(main(),indent=2))
