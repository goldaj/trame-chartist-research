"""D1-1225: exact fixture for monotone matching ambiguity, no market fit."""
import json,numpy as np
def match(s,v,k,mode):
    a=[i for i in range(k) if s[i]>0];b=[i for i in range(k) if s[i]<0]
    if len(a)!=len(b):return -1
    edges=[[j for j,z in enumerate(b) if abs(z-i)<=4 and (mode=="plain" or ((v[i]==v[z])==(mode=="typed")))] for i in a]
    counts={0:1}
    for l in edges:
        new={}
        for mask,n in counts.items():
            for j in l:
                bit=1<<j
                if not mask&bit:
                    k2=mask|bit;new[k2]=min(3,n+new.get(k2,0))
        counts=new
        if not counts:break
    return counts.get((1<<len(b))-1,0)
def check():
    from itertools import product, permutations
    out=dict(words=0,multiple_smaller_and_later_feasible=0,count_decreases=0)
    for w in product(range(4),repeat=8):
        a,b=np.divmod(np.array(w),2);s=2*a-1;prev=-1
        for k in (4,6,8):
            n=match(s,b,k,"typed")
            if n<0:continue
            plus=np.flatnonzero(s[:k]>0);minus=np.flatnonzero(s[:k]<0)
            count=min(3,sum(all(abs(i-j)<=4 and b[i]==b[j] for i,j in zip(plus,p)) for p in permutations(minus)))
            assert count==n
            if prev>=2 and n>=1:
                out["multiple_smaller_and_later_feasible"]+=1
                out["count_decreases"]+=n<prev
            prev=n
        out["words"]+=1
    assert out["multiple_smaller_and_later_feasible"]>0 and out["count_decreases"]==0
    print(json.dumps(out,sort_keys=True))
if __name__=="__main__":check()
