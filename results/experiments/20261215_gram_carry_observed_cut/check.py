from itertools import product,accumulate
from collections import defaultdict,Counter
import json
N=7
B=3
alphabet=range(-2,3)

def md(w,carry):
    s=0;marks=[];multi=[];p=0
    for i,r in enumerate(w,1):
        p+=abs(r);s+=abs(r)
        if s>=B:
            m=s//B; marks.append(i);multi.append(m)
            s=s%B if carry else 0
        if carry:assert sum(multi)==p//B and s==p%B
    return tuple(marks),tuple(multi)

def read(w,k,final):
    p=[0]+list(accumulate(w));x=tuple(p[b]-p[a] for a,b in zip((0,)+k[:-1],k))
    assert k[-1]==N and sum(x)==sum(w)
    return k,x,final

def load(w,c):
    k,m=md(w,c);closed=bool(k and k[-1]==N)
    assert all(x==1 for x in m)
    k=k if closed else k+(N,)
    f=tuple(round(i*N/len(k)) for i in range(1,len(k)+1))
    assert len(k)==len(f)==len(set(f))
    return read(w,k,closed),read(w,f,closed)

def target(w):
    return next((1 if q>0 else -1 for q in accumulate(w) if abs(q)>=B),0)

def main():
    D={n:defaultdict(lambda:[0,0,None]) for n in ('reset','carry','reset_grid','carry_grid','reset_bag_time','carry_bag_time')}
    moves=0;size=Counter();cuts_changed=0
    for w in product(alphabet,repeat=N):
        bit=1<<(target(w)+1)
        r,rg=load(w,False);c,cg=load(w,True)
        size[len(r[0]),len(c[0])]+=1
        moves+=r[0]!=c[0]
        cuts_changed+=len(r[0])!=len(c[0])
        for z,n in zip((r,c,rg,cg,r[1:],c[1:]),D):
            v=D[n][z];v[0]|=bit;v[1]+=1
            if v[2] is None:v[2]=w
    H={}
    for n,X in D.items():
        by=defaultdict(Counter)
        for k,(b,f,_) in X.items():
            b0=by[len(k[0])];b0['vocabulary']+=1;b0['paths']+=f
            if b.bit_count()==1:b0['certified']+=f
        H[n]=dict(vocabulary=len(X),max_collision=max(z[1] for z in X.values()),certified=sum(b['certified'] for b in by.values()),by_size=by)
    example={}
    for w in product(alphabet,repeat=N):
        r,_=load(w,False);c,_=load(w,True)
        for k,m,other in (('reset_ambiguous',r,c),('carry_ambiguous',c,r)):
            if k in example:continue
            bad,good=('reset','carry') if k.startswith('reset') else ('carry','reset')
            if D[bad][m][0].bit_count()==1 or D[good][other][0].bit_count()!=1:continue
            canonical=D[bad][m][2]
            if target(canonical)!=target(w):example[k]=(canonical,w)
        if len(example)==2:break
    for k,(w,u) in example.items():
        bad=k.startswith('carry')
        assert load(w,bad)[0]==load(u,bad)[0] and target(w)!=target(u)
        assert load(w,not bad)[0]!=load(u,not bad)[0]
    print(json.dumps(dict(paths=len(alphabet)**N,changed_positions=moves,changed_reads=cuts_changed,
        sizes={f'{a}/{b}':v for (a,b),v in sorted(size.items())},example=example,out=H),indent=2))
if __name__=="__main__":main()
