"""Find the shortest counterexample up to a declared search cap and alphabet."""
import json
from research.trame_parallel.gram_joint_route import parse

def words(n,prefix=(),m=-1):
    if not n:
        yield prefix
        return
    for a in range(min(m+1,3)+1):
        yield from words(n-1,prefix+(a,),max(m,a))

def run(cap=14):
    tried={}
    for n in range(5,cap+1):
        tried[n]=0
        for w in words(n):
            for split in range(2,n-2):
                tried[n]+=1
                _,_,pair,joint=parse(w,split)
                if pair and not joint:
                    assert pair==n and w[-1]!=w[split]
                    assert parse(w[:-1],split)[2]==0
                    return dict(minimum=n,split=split,witness=w,cuts=parse(w,split),tests=tried)
    return dict(minimum=None,cap=cap,tests=tried)
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
