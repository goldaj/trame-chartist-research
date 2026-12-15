from itertools import product
from collections import Counter
import json
def run(seq,times,lifo):
    q=[];tot=sign=second=vol=0;closed=[]
    for t,x in zip(times,seq):
        s=(x>0)-(x<0);n=abs(x)
        while n and q and q[0][1]!=s:
            idx=-1 if lifo else 0
            j,side,m=q[idx]
            v=min(n,m);n-=v;m-=v
            vol+=v;tot+=v*(t-j);sign+=v*(t-j)*side;second+=v*(t-j)**2
            if m:q[idx]=(j,side,m)
            else:q.pop(idx)
        if n:q.append((t,s,n))
        closed.append((vol,tot,sign,second))
    end=times[-1]
    rem=sum(m*(end-k) for k,s,m in q)
    rs=sum(s*m*(end-k) for k,s,m in q)
    return (vol,tot,sign,second,rem,rs),closed
def area(seq,t):
    b=a=s=0
    for v,l,r in zip(seq,t,t[1:]):
        b+=v; a+=abs(b)*(r-l); s+=b*(r-l)
    return a,s
out={}
for name,t in [('equal',tuple(range(7))),('irregular',(0,1,3,4,8,9,15))]:
    c=Counter();ex=None
    for w in product(range(-2,3),repeat=7):
        a,b=area(w,t)
        F,f=run(w,t,False);L,l=run(w,t,True)
        assert F[0]==L[0]==(sum(map(abs,w))-abs(sum(w)))//2
        for p in (F,L):
            assert p[1]+p[4]==a and p[2]+p[5]==b
        assert F[1]-L[1]==L[4]-F[4] and F[2]-L[2]==L[5]-F[5]
        for z in range(1,len(w)):
            for q,row in ((False,f),(True,l)):
                a0,_=run(w[:z],t[:z],q)
                assert a0[:4]==row[z-1]
        c['words']+=1
        if F[0]==0:c['no_pair']+=1
        if sum(w)==0:
            assert F[4:]==L[4:]==(0,0) and F[1:3]==L[1:3]
            if F[0]:
                c['closed_with_pairs']+=1
                if F[3]!=L[3]:
                    c['closed_second_moment_differs']+=1
                    if ex is None:ex=dict(synthetic_word=w,fifo=F,lifo=L)
        else:
            c['terminal_open']+=1
            if F[1:3]!=L[1:3]:c['open_first_moment_differs']+=1
    out[name]=dict(counts=c,fixture=ex)
print(json.dumps(out,indent=2))
