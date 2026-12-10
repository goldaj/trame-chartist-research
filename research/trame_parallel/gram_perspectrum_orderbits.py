"""Finite-volume compression audit of closure time, not market labels."""
from itertools import product
from collections import defaultdict,Counter
from math import log2
import json
from research.trame_parallel import gram_perspectrum as ref
from research.trame_parallel.gram_perspectrum_guard import examine
from research.trame_parallel.valid_perspectrum_dfa import reachable,minimize,DONE

def metrics(c):
    n=sum(c.values())
    duration_error=n-max(c.values())
    binary_error=min(c.get(0,0),n-c.get(0,0))
    entropy=sum(v*log2(n/v) for v in c.values())
    return duration_error,binary_error,entropy

def main():
    s,e=reachable();q,rows,_=minimize(s,e)
    start,done=q[0],q[s.index(DONE)]
    t=[(''.join(v),ref.scan(v),examine(v,rows,start,done)) for v in product("ABC",repeat=10)]
    assert sum(a>0 for _,a,b in t)==14994 and sum(b>0 for _,a,b in t)==48
    output={}
    for col,name in ((1,"standard"),(2,"guard")):
        result={}
        witness=None
        for width in range(11):
            grp=defaultdict(Counter);examples={}
            for rec in t:
                w=rec[0];goal=rec[col]
                key=tuple(w.count(k) for k in "ABC"),w[10-width:]
                grp[key][goal]+=1
                seen=examples.setdefault(key,[w,goal])
                if seen[1]!=goal:
                    witness={"width":width,"pair":[seen,[w,goal]]}
            a,b,c=zip(*(metrics(v) for v in grp.values()),strict=True)
            result[width]=dict(groups=len(grp),duration_error=sum(a),closing_error=sum(b),
                               conditional_bits=float(sum(c)/len(t)))
            if width:
                assert result[width]["duration_error"]<=result[width-1]["duration_error"]
        assert result[10]["duration_error"]==0
        output[name]={"grid":result,"last_witness":witness}
    print(json.dumps(output,indent=2))


if __name__=="__main__":
    main()
