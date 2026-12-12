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

def main():
    where={}; diff=None; count=Counter();causes=Counter()
    for seq in product(ALPH,repeat=8):
        src,frag=parse(seq,"dual")
        assert tuple(x for t in src for x in t[2])+frag[1]==seq
        assert frag[2]>0 and frag[3]>0
        assert all(t[1]-t[0]<=t[4] and sum(x!=0 for x in t[2])<=t[5] for t in src)
        bounds=tuple(t[1] for t in src)
        count["words"]+=1
        for mode in ("fixed","staticmax"):
            count["same_"+mode]+=bounds==tuple(t[1] for t in parse(seq,mode)[0])
        for k in range(9):
            old,f=parse(seq[:k],"dual")
            assert old==tuple(t for t in src if t[1]<=k)
            assert f[0]==(old[-1][1] if old else 0) and f[2]>0 and f[3]>0
            assert f[1]==seq[(old[-1][1] if old else 0):k]
            count["prefixes"]+=1
        causes.update(t[3] for t in src)
        key=(tuple(sorted(seq)),bounds)
        reasons=tuple(t[3] for t in src)
        if key in where and where[key][1]!=reasons and not diff:
            diff=(where[key][0],seq)
        else:
            where[key]=(seq,reasons)
    assert diff is not None
    print(json.dumps(dict(counts=count,closures=causes,fixture=[dict(word=w,ends=[t[1] for t in parse(w,"dual")[0]],why=[t[3] for t in parse(w,"dual")[0]]) for w in diff])))
if __name__=="__main__":main()
