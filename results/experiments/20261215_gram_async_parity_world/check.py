from itertools import product
from fractions import Fraction
import json
W=list(product((-1,1),repeat=6))
def weight(x,persistent):
    same=sum(a==b for a,b in zip(x,x[1:]))
    return (persistent**same)*((5-persistent)**(5-same))
def phase(z):return (-1)**(z+1)
def predict(A,B,a,b):
    # no later value accessed than what source supplies at origin
    assert len(A)==5-a and len(B)==5-b
    d=max(a,b)
    return dict(A_only=A[-1],B_only=B[-1],latest=A[-1]*B[-1], latest_inverted=-A[-1]*B[-1],
        synchronous=A[4-d]*B[4-d]*phase(d),
        age_aware=A[-1]*B[-1]*phase(b),
        ages_swapped=A[-1]*B[-1]*phase(a))
assert predict([1]*5,[1]*5,0,0)['age_aware']==-1
assert predict([1]*5,[1]*4,0,1)['age_aware']==1
DEN=4*5**10
groups={};summ={}
for a,b in product(range(3),repeat=2):
    counts={};n=0
    for A,B in product(W,repeat=2):
        mass=weight(A,4)*weight(B,1);n+=mass
        label=A[-1]*B[-1]
        q=predict(A[:5-a],B[:5-b],a,b)
        for k,r in q.items():counts[k]=counts.get(k,0)+mass*int(r==label)
    assert n==DEN
    assert Fraction(counts['A_only'],n)==Fraction(1,2)==Fraction(counts['B_only'],n)
    assert Fraction(counts['age_aware'],n)==(1+Fraction(3,5)**(a+b+2))/2
    assert Fraction(counts['synchronous'],n)==(1+Fraction(3,5)**(2*max(a,b)+2))/2
    groups[f'{a}-{b}']={k:float(Fraction(v,n)) for k,v in counts.items()}
    for k,v in counts.items():summ[k]=summ.get(k,0)+v
print(json.dumps(dict(words_age_pairs=9*len(W)**2,mass_per_age_pair=DEN,parts=groups,
                      scores={k:float(Fraction(v,9*DEN)) for k,v in summ.items()}),indent=2))

