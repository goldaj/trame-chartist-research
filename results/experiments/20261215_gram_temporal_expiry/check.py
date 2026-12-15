from itertools import product
from collections import Counter
import json
def parse(x,h,lifo):
    p=[];e=[];r=[];high=0;age=0
    for t,b in enumerate(x,1):
        while p and t-p[0][0]>h:r.append((t,*p.pop(0)))
        if b:
            if not p or p[0][1]==b:p.append((t,b))
            else:
                i,s=p.pop(-1 if lifo else 0)
                e.append((t,t-i,b))
        high=max(high,len(p));age=max(age,t-p[0][0] if p else 0)
    assert sum(i!=0 for i in x)==2*len(e)+len(r)+len(p)
    return e,r,p,high,age
def dates(e):return [k for k,*_ in e]
D=Counter();E={}
for x in product((-1,0,1),repeat=8):
    a,r,p,h,j=parse(x,3,False);b,s,q,k,l=parse(x,3,True);c,_,n,H,J=parse(x,99,False)
    for name,v,z,h0,j0 in [('fifo',a,r,h,j),('lifo',b,s,k,l),('fixed',c,[],H,J)]:
        D[name+'_events']+=len(v);D[name+'_expirations']+=len(z)
        D[name+'_max_pending']=max(D[name+'_max_pending'],h0)
        D[name+'_max_age']=max(D[name+'_max_age'],j0)
    for label,v,w in [('fifo_lifo',a,b),('fifo_unbounded',a,c)]:
        if len(v)!=len(w):D[label+'_number_diff']+=1
        else:
            D[label+'_number_same']+=1
            if dates(v)!=dates(w):
                D[label+'_same_number_date_diff']+=1
                E.setdefault(label,(x,dates(v),dates(w)))
    for i in range(len(x)):
        for t,life,lifo,f in [(a,3,False,r),(b,3,True,s),(c,99,False,[])]:
            v,w,*_=parse(x[:i],life,lifo)
            assert v==[z for z in t if z[0]<=i] and w==[z for z in f if z[0]<=i]
assert D['fifo_max_age']==D['lifo_max_age']==3
print(json.dumps(dict(words=3**8,counts=dict(D),examples=E),indent=2))
