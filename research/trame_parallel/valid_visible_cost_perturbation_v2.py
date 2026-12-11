"""Measure closure sensitivity at unchanged D1 origins, without targets."""
from pathlib import Path
import json,inspect
import numpy as np
from research.token_grammar import visible_cost_d1_1035 as m
def main():
    with np.load("experiments-local/visible_cost_d1_1035/a/private_predictions.npz",allow_pickle=False) as z:t=z["t"]
    assert len(t)==1826 and t.max()<m.tr.END
    ht,hx=m.read("H1",Path("input"),m.tr.H1)
    stock=m.cost;out={};ref=None;r=None;equal=None
    # Scale the sentinel and keep the original lower cost class (2) under ±1 perturbation.
    exec(inspect.getsource(m.shortest).replace('10*n','10000*n'),m.__dict__)
    exec(inspect.getsource(m.cuts).replace('>=2','>=199'),m.__dict__)
    for extra in (0,-1,1):
        m.cost=lambda i,j:100*stock(i,j)+extra*(j-i>2)
        m.TABLE={n:np.array([m.shortest(m.word(i,n)) for i in range(3**n)]) for n in range(4,m.W+1)}
        # Only the closure and equality timestamps are used; scaled cost is never fitted.
        mat,ok,active=m.make(ht,hx,t-2*m.tr.DAY)
        assert np.all(ok)
        n=mat["front"][:,-4];e=mat["equal"][:,-4]
        if ref is None:ref=active;r=n;equal=e;assert ref.sum()==57
        both=active&ref
        out[extra]=dict(n=int(active.sum()),retained=int(both.sum()),lost=int((ref&~active).sum()),added=int((active&~ref).sum()),timing_change_joint=int((both&(r!=n)).sum()),equal_timing_changed=int((equal!=e).sum()))
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":main()

