from itertools import product,combinations
from collections import Counter,defaultdict
import json
P=(1,-1,1); N=(-1,1,-1)

def scan(w):
    states={(0,0)}
    for k,x in enumerate(w,1):
        extra=set()
        for i,j in states:
            if i<3 and x==P[i]:extra.add((i+1,j))
            if j<3 and x==N[j]:extra.add((i,j+1))
        states |= extra
        if (3,3) in states:return k
    return 0

def quotient(w):
    old=0; blocks=[]
    for i,x in enumerate(w,1):
        if not x:continue
        if x!=old:blocks.append(1);old=x
        else:blocks[-1]=2
        n=len(blocks)
        if n>=6 or n==5 and max(blocks[1],blocks[3])==2 or n==4 and min(blocks[1],blocks[2])==2:
            return i,n
    return 0,len(blocks)

def main():
    n=Counter(); ways=Counter(); hist=Counter()
    for w in product((-1,0,1),repeat=10):
        n["words"]+=1
        a=scan(w);b,count=quotient(w)
        if a!=b:raise AssertionError((w,a,b,count))
        if a:
            assert scan(w[:a-1])==0 and quotient(w[:a-1])[0]==0
            ways[count]+=1;hist[a]+=1;n["closes"]+=1
        else:n["open"]+=1
    print(json.dumps(dict(metrics=n,branches=ways,durations=hist),indent=2))
if __name__=="__main__":main()
