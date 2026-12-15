from itertools import product
from collections import Counter
import json
def step(s,x,i,rule):
    if s is None:return (i,x,1)
    j,a,n=s
    if rule=='clock4':
        new=(i%4==0)
    else:
        new=(x!=a or n==4 or (rule=='hybrid8' and i%8==0))
    return (i,x,1) if new else (j,x,n+1)
def replay(w,rule):
    z=[None]
    for i,x in enumerate(w):z.append(step(z[-1],x,i,rule))
    return z
def simulate(w,h,rule,ref):
    states={step(ref[h],x,h,rule) for x in (0,1)}
    assert ref[h+1] in states
    first=None; first_sign=None; peak=len(states)
    for i in range(h+1,len(w)):
        states={step(s,w[i],i,rule) for s in states}
        assert ref[i+1] in states
        if first is not None:assert len(states)==1
        if len(states)==1 and first is None:first=i-h
        if len({s[1] for s in states})==1 and first_sign is None:first_sign=i-h
        peak=max(peak,len(states))
    return first,first_sign,peak
out={}
for rule in ('clock4','event4','hybrid8'):
    hist=Counter();false_sign=0; constant=0;constant_unresolved=0; peak=0; bound=0;n=0;nb=0;nt=0
    by={h:Counter() for h in range(1,9)}
    for w in product((0,1),repeat=12):
        ref=replay(w,rule)
        nb+=sum(s is not None and s[-1]==1 for s in ref[2:])
        nt+=1
        for h in by:
            first,sign,p=simulate(w,h,rule,ref)
            q=str(first) if first is not None else 'open_at_end'
            hist[q]+=1;by[h][q]+=1;n+=1
            peak=max(peak,p)
            false_sign += sign is not None and (first is None or sign<first)
            flat=len(set(w[h+1:]))==1
            constant+=flat;constant_unresolved+=flat and first is None
            if rule!='event4':
                for tail in ((0,)*8,(1,)*8,(0,1)*4,(1,0)*4):
                    long=w+tail
                    dt,_,_=simulate(long,h,rule,replay(long,rule))
                    assert dt is not None and dt<=(8 if rule=='hybrid8' else 4)
                    bound=max(dt,bound)
    out[rule]=dict(windows=n,delay_histogram=hist,by_hole=by,false_terminal_sign_certificates=false_sign,
        unresolved_constant_suffix=constant_unresolved,constant_suffix_cases=constant,peak_states=peak,
        complete_word_internal_boundaries=nb,words=nt,max_on_explicit_extensions=bound if rule!='event4' else None)
print(json.dumps(out,indent=2))
