from itertools import product
from collections import defaultdict
import json
A=((0,1),(1,2),(2,3),(0,3),(0,0),(3,3))
N=7

def parse(w):
    f=[];target=0;i=0
    l,h=w[0];L,H=l,h
    for j,(a,b) in enumerate(w[1:],1):
        if max(l,a)>min(h,b):
            if not f:target=1 if a>h else -1
            f.append((j-i,L,H,l,h))
            i=j;l,h=a,b;L,H=a,b
        else:l,h=max(l,a),min(h,b);L,H=min(L,a),max(H,b)
    f.append((len(w)-i,L,H,l,h))
    return f,target

def code(f):
    return dict(duration=tuple(j for j,_,_,_,_ in f),
        envelope=tuple((j,L+H) for j,L,H,_,_ in f),
        midpoint=tuple((j,l+h) for j,_,_,l,h in f),
        coarsened=tuple((j,(l+h)//4) for j,_,_,l,h in f),
        exact=tuple((j,l,h) for j,_,_,l,h in f))

def main():
    D={n:defaultdict(lambda:[0,0,{}]) for n in code([(1,0,3,1,2)])}
    for w in product(A,repeat=N):
        f,h=parse(w)
        if len(f)>1:
            p=f[0];q=f[1]
            assert p[4]<q[3] if h>0 else p[3]>q[4]
        if all(x!=A[-1] for x in w): # deterministic proper subset for prefix mutations
            for n in range(1,len(w)):
                fr,t=parse(w[:n])
                assert fr[:-1]==f[:len(fr)-1]
                if len(fr)>1:assert t==h
        for n,k in code(f).items():
            e=D[n][k];e[0]|=1<<(h+1);e[1]+=1
            if len(e[2])<2:e[2].setdefault(h,w)
    result={};example={}
    for n,X in D.items():
        total=len(A)**N
        cert=sum(v[1] for v in X.values() if v[0].bit_count()==1)
        result[n]=dict(vocab=len(X),certain=cert,ambiguous=total-cert,max_collision=max(v[1] for v in X.values()))
        if n in ('envelope','coarsened'):
            z=next((v[2] for v in X.values() if -1 in v[2] and 1 in v[2]),None)
            if z:
                wa,wb=z[-1],z[1]
                assert code(parse(wa)[0])[n]==code(parse(wb)[0])[n]
                example[n]=[wa,wb]
    assert result['midpoint']['certain']==result['exact']['certain']==total
    print(json.dumps(dict(paths=total,result=result,examples=example),indent=2))
if __name__=="__main__":main()
