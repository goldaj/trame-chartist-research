import json
from collections import Counter
from itertools import product

ALPH=(-1,0,1)
def parse(seq,mode):
    j=0; buf=[]; num=0; abc=set(); out=[]; T,M=(4,3)
    for i,x in enumerate(seq,1):
        assert x in ALPH
        buf.append(x)
        if x:num+=1;abc.add(x)
        hit_t=i-j>=T
        hit_m=mode=="dual" and num>=M
        if not (hit_t or hit_m):continue
        reason="both" if hit_t and hit_m else "time" if hit_t else "motion"
        out.append((j,i,tuple(buf),reason,T,M))
        T,M=(6,2) if len(abc)==1 and mode!="fixed" else (4,3)
        j=i;buf=[];num=0;abc=set()
    return tuple(out),(j,tuple(buf),T-len(buf),M-num)

def neighbors(w):
    yield w
    for i,x in enumerate(w):
        for y in ((-1,1) if x==0 else (0,)):
            yield w[:i]+(y,)+w[i+1:]
def f(seq,mode):
    return {(t[1],t[3]) for t in parse(seq,mode)[0]}
def main():
    words=list(product(ALPH,repeat=8));modes=("dual","fixed","staticmax")
    look={k:{w:f(w,k) for w in words} for k in modes}
    out={m:Counter() for m in modes}; counter=0; ex=None
    for w in words:
        N=list(neighbors(w))
        for n in range(9):
            assert set(neighbors(w[:n]))==set(v[:n] for v in N)
            counter+=1
        for mode,stat in out.items():
            B=[look[mode][v] for v in N]
            C=[{a for a,_ in z} for z in B]
            exact=set.intersection(*B);ends=set.intersection(*C);possible=set.union(*C)
            stat.update(dict(nominal=len(B[0]),guaranteed_end=len(ends),guaranteed_pair=len(exact),possible_end=len(possible),ambiguous_cause=len(ends)-len(exact),alt_positions=len(possible-C[0])))
            assert len(exact)<=len(ends)<=len(C[0])<=len(possible)
            if mode=="dual" and ex is None and len(ends)>len(exact):
                q=min(ends-{i for i,_ in exact})
                ex=[w,q,sorted(set.union(*B)&{(q,k) for k in ("both","time","motion")})]
        assert all((i,r) in f(w[:i],"dual") for i,r in look["dual"][w])
    assert ex is not None
    print(json.dumps(dict(words=len(words),prefix_projections=counter,modes=out,example=ex)))
if __name__=="__main__":main()
