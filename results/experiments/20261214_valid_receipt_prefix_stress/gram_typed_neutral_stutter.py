from itertools import product
from collections import Counter
import json
RULE={'UUFDD':-1,'DDFUU':1}

def emit(w,naive=False):
    a=0;q=[];out=[]
    for i,x in enumerate(w):
        if x=='?':q=[];continue
        if x=='I' and not naive:continue
        a+=1;q=(q+[(i,'F' if x=='I' else x)])[-5:]
        m=''.join(v for _,v in q)
        if m in RULE:out.append((a,q[0][0],i,RULE[m]))
    return out

def run():
    out=Counter();sample=None
    for chars in product('UDF',repeat=7):
        w=''.join(chars)
        orig=emit(w);expected=[(a,s) for a,_,_,s in orig]
        out['base_words']+=1;out['base_emit']+=bool(orig)
        for t in range(8):
            v=w[:t]+'I'+w[t:]
            clean=emit(v);assert [(a,s) for a,_,_,s in clean]==expected
            out['stutter_checks']+=1
            q=w[:t]+'?'+w[t:]
            M=emit(q);assert all(not lo<t<hi for _,lo,hi,_ in M)
            out['gap_changes']+=len(M)!=len(orig)
            raw=emit(v,True)
            out['naive_extra']+=len(raw)>len(orig)
            out['naive_missing']+=len(raw)<len(orig)
            out['naive_polarity_list_diff']+=[r[-1] for r in raw]!=[r[-1] for r in orig]
            if sample is None and raw and not orig:sample=dict(word=w,insertion=t,polluted=v,events=raw)
    return dict(counts=out,fixture=sample)
if __name__=='__main__':print(json.dumps(run(),indent=2))
