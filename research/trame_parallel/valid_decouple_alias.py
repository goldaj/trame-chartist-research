"""Synthetic audit: one 2x2 cell change and strict determinant reversal."""
import itertools, json

def det(x):
    a,b,c,d=x
    return a*d-b*c

def majority(x):
    a,b,c,d=x
    return a+b-c-d,a+c-b-d

def run(depth=16):
    checked=flips=without_ties=0
    neutral_witness=None
    for x in itertools.product(range(depth+1),repeat=4):
        old=det(x)
        if not old:
            continue
        for i in range(4):
            y=tuple(v+(i==k) for k,v in enumerate(x))
            new=det(y)
            checked+=1
            if old*new<0:
                flips+=1
                assert all(a*b>0 for a,b in zip(majority(x),majority(y))), (x,y)
            if new==0:
                without_ties+=1
                if neutral_witness is None and 0 in majority(y):
                    neutral_witness=(x,y)
    assert flips>0 and neutral_witness is not None
    return dict(bound_per_initial_cell=depth,nonzero_departures_checked=checked,
                strict_reversals=flips,strict_reversals_rejected_by_guard=0,
                entries_to_zero=without_ties,entry_to_zero_with_majority_tie=neutral_witness)

if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))

