"""Structural audit of the strict two-sided walk boundary."""
from collections import Counter
from itertools import product
import json
import numpy as np
from research.token_grammar.twoparse_d1_865 import score

def accepts(w, sign):
    levels={0}
    for i,c in enumerate(w):
        moves=(-1,0,1) if c==0 else (sign*c,)
        levels={a+d for a in levels for d in moves if a+d>0 or (a+d==0 and i==len(w)-1)}
    return 0 in levels

def main():
    hist={};witness=None;counter=None
    for n in range(4,10):
        w=np.array(list(product((-1,0,1),repeat=n)))
        _,_,flags=score(w)
        count=Counter()
        for row,v in zip(w,flags[:,-1],strict=True):
            z=np.count_nonzero(row==0)
            accept=sum(row!=0)>=2 and accepts(row,1) and accepts(row,-1)
            assert accept==bool(v.all())
            if accept:
                assert row[0]==row[-1]==0 and z>=4
                count[int(z)]+=1
                if z==4 and witness is None:witness=list(map(int,row))
            elif z==4 and row[0]==row[-1]==0 and sum(row!=0)>=2 and counter is None:
                counter=list(map(int,row))
        hist[n]=dict(n=len(w),accepted=count)
    assert witness and counter
    print(json.dumps(dict(hist=hist,witness=witness,counter=counter),sort_keys=True,indent=2))
if __name__=="__main__":main()
