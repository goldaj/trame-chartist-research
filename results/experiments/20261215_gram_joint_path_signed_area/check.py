from itertools import product
from collections import defaultdict
import json
N=8
S=((1,0),(-1,0),(0,1),(0,-1))

def gram(w):
    x=y=A0=F=0
    M=[];T=[]
    for dx,dy in w:
        A0+=x*dy-y*dx;x+=dx;y+=dy
        if dx:M.append(dx)
        if dy:T.append(dy)
        if not F and max(x,y)>=2:F=1 if x>=2 else 2
    return (tuple(M),tuple(T)),A0,F

def main():
    book={n:defaultdict(lambda:[0,0,0]) for n in ('marginal','area','absolute','two_halves','combined')}
    words={n:{} for n in ('marginal','absolute','area')}
    example={}
    for w in product(S,repeat=N):
        m,a,c=gram(w)
        n,b,t=gram(tuple((y,x) for x,y in w))
        assert m==n[::-1] and a==-b and (c==t==0 or c+t==3)
        p=gram(w[:4])[1];q=gram(w[4:])[1]
        keys={'marginal':m,'area':(m,a),'absolute':(m,abs(a)),'two_halves':(m,p,q),'combined':(m,p,q,a)}
        for n,k in keys.items():
            book[n][k][c]+=1
            if n in words and n not in example:
                prior=words[n].get(k)
                if prior is not None and prior[0]!=c:
                    example[n]=[prior,[c,w]]
                    words[n].clear()
                else:words[n][k]=[c,w]
    out={}
    for n,X in book.items():
        cert=amb=0
        for a,b,c in X.values():
            if sum(v>0 for v in (a,b,c))==1:cert+=a+b+c
            amb+=a*b+a*c+b*c
        out[n]=dict(vocab=len(X),certain=cert,ambiguous=4**N-cert,
                    cross_target_collision_pairs=amb,max_bucket=max(sum(k) for k in X.values()))
    w=tuple(S[j] for j in (0,0,2,2,1,1,3,3))
    r=tuple((dy,dx) for dx,dy in w)
    m0,a0,t0=gram(w);m1,a1,t1=gram(r)
    assert m0==m1 and (t0,t1)==(1,2) and a0==-a1
    example["axis_mirror"]=[[t0,w,a0],[t1,r,a1]]
    print(json.dumps(dict(words=4**N,results=out,collision_examples=example),indent=2))
if __name__=="__main__":main()
