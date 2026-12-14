from itertools import product, permutations
from collections import Counter
import json

ARMS=((1,0),(0,1),(1,1),(2,1),(1,2),(2,2))
WORDS={g:set(permutations((1,)*g[0]+(-1,)*g[1])) for g in ARMS}
def slow(balance,times,word,k):
    pool=[(i,1 if balance>0 else -1) for i in times]
    for s in word:
        if pool and pool[-1][1]!=s:pool.pop()
        else:pool.append((k,s))
    return tuple(i for i,s in pool)
def step(b,F,L,a,c,k):
    out=b+a-c
    assert len(F)==len(L)==abs(b)
    if b*out<=0:return out,(k,)*abs(out),(k,)*abs(out)
    opp=c if b>0 else a
    most=min(abs(b),abs(out));least=max(0,abs(b)-opp)
    return out,F[:most]+(k,)*(abs(out)-most),L[:least]+(k,)*(abs(out)-least)
def main():
    stats=Counter();fixture=None
    for blocks in product(ARMS,repeat=4):
        b=0;S={()};F=L=()
        stats["sequences"]+=1
        for k,g in enumerate(blocks,1):
            S={slow(b,state,word,k) for state in S for word in WORDS[g]}
            b,F,L=step(b,F,L,*g,k)
            assert F in S and L in S
            assert all(len(state)==len(F) and all(f<=x<=l for f,x,l in zip(F,state,L)) for state in S)
            ss=set(map(sum,S)); assert min(ss)==sum(F) and max(ss)==sum(L)
            stats["prefixes"]+=1
            if len(S)>1:stats[f"ambiguous_group_{k}"]+=1
            if len(ss)<max(ss)-min(ss)+1:
                stats["missing_sum_prefixes"]+=1
                if fixture is None:fixture=dict(groups=blocks[:k],agesums=sorted(ss))
            if k==len(blocks) and len(ss)>1:
                stats["max_sum_range"]=max(stats["max_sum_range"],sum(L)-sum(F))
    print(json.dumps(dict(metrics=dict(stats),hole_fixture=fixture),indent=2))
if __name__=="__main__":main()
