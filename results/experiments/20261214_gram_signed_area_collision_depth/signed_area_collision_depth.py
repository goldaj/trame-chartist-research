from collections import Counter
import json

STEPS=((1,0),(-1,0),(0,1),(0,-1))
LETTERS=("x+","x-","y+","y-")
LIMIT=12

def decode(v,k):
    return tuple((v>>(2*(k-1-i)))&3 for i in range(k))

def check(word):
    x=y=s=0
    for k,j in enumerate(word,1):
        a,b=STEPS[j];s+=x*b-y*a;x+=a;y+=b
        if abs(s)>=4:return k,1 if s>0 else -1
    return None

def bucket(word):
    n=tuple(word.count(i) for i in range(4))
    return (len(word),*n,word[0],word[-1],sum((a//2)!=(b//2) for a,b in zip(word,word[1:])))

def run():
    groups={}
    total=Counter()
    quiet=Counter()
    examples={}
    def dfs(n,x,y,s,c,change,code,head,last):
        total[n]+=1
        if abs(s)>=4:
            sign=int(s>0)
            k=(n,*c,head,last,change)
            if k not in groups:groups[k]=[0,0,code,code]
            p=groups[k]
            if p[sign]==0:p[sign+2]=code
            p[sign]+=1
            if p[0] and p[1] and n not in examples:
                examples[n]=(k,p[2],p[3])
            return
        quiet[n]+=1
        if n==LIMIT:return
        for i,(dx,dy) in enumerate(STEPS):
            c[i]+=1
            dfs(n+1,x+dx,y+dy,s+x*dy-y*dx,c,change+int(n>0 and i//2!=last//2),(code<<2)|i,head if n else i,i)
            c[i]-=1
    dfs(0,0,0,0,[0]*4,0,0,-1,-1)
    for n in range(1,LIMIT+1):
        assert total[n]==4*quiet[n-1]
    result={}
    for n in range(1,LIMIT+1):
        G=[v for k,v in groups.items() if k[0]==n]
        amb=[v for v in G if v[0] and v[1]]
        result[n]=dict(traversed=total[n],survivors=quiet[n],emitted=total[n]-quiet[n],
                       groups=len(G),mixed_groups=len(amb),
                       ambiguous_prefixes=sum(v[0]+v[1] for v in amb),
                       lower_error_static=sum(min(v[:2]) for v in amb))
        assert sum(v[0]+v[1] for v in G)==result[n]["emitted"]
    assert sum(result[i]["emitted"] for i in range(1,9))==7040
    assert sum(result[i]["groups"] for i in range(1,9))==2272
    assert not any(result[i]["mixed_groups"] for i in range(1,9))
    witness=None
    if examples:
        n=min(examples)
        key,a,b=examples[n]
        words=[decode(v,n) for v in (a,b)]
        assert bucket(words[0])==bucket(words[1])==key
        assert [check(w) for w in words]==[(n,-1),(n,1)]
        witness={"n":n,"key":key,"minus":[LETTERS[k] for k in words[0]],"plus":[LETTERS[k] for k in words[1]]}
    return dict(by_length=result,first_witness=witness)

if __name__=="__main__":
    print(json.dumps(run(),indent=2))
