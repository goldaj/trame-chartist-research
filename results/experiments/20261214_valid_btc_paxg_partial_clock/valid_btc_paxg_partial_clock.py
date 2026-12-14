from h1_btc_paxg_handshake_admission import masks
from gram_handshake_partial_clock import INIT,step
from pathlib import Path
from collections import Counter
import json,sys
def run(btc,paxg):
    E,T=masks(btc,paxg)
    S={INIT};prev=None;C=Counter();cert={}
    for t,(a,b) in E.items():
        if prev is None or t-prev!=1:S={INIT}
        prev=t; modes=(False,True) if a and b else (False,)
        F={step(z,a,b,t,r) for z in S for r in modes}
        outcomes={z[-1] for z in F}
        state={(z[0],0,0,0,None) if z[-1] else z for z in F}
        S=state
        true=outcomes-{None}
        at={e[:2] for e in true}
        C['possible']+=bool(true)
        C['certain_occurrence']+=None not in outcomes
        C['certain_sign_time']+=None not in outcomes and len(at)==1
        strict=None not in outcomes and all(k<r<h for h,_,k,r in true)
        C['all_paths_three_clocks']+=strict
        C['all_paths_full_same']+=strict and len(true)==1
        if strict and len(at)==1:cert[t]=next(iter(at))[1]
        A=T['AB'].get(t);B=T['BA'].get(t)
        if A and B and A[0]==B[0]:
            C['uniform_same_direction']+=1
            C['uniform_consensus_unfounded']+=not (None not in outcomes and at=={(t,A[0])})
        if t in T['strict']:
            C['strict_not_robust_all_orders']+=not strict
            C['strict_not_robust_event_all_orders']+=None in outcomes
    return dict(hours=len(E),strict_initial=len(T['strict']),certain_strict_intersection=len(set(cert)&set(T['strict'])),counts=C)
if __name__=='__main__':print(json.dumps(run(*map(Path,sys.argv[1:])),indent=2))
