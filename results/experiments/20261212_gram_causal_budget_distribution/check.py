from collections import Counter,defaultdict
from itertools import product
from math import comb
from fractions import Fraction
def boundaries(k):
    return tuple((12*j+k-1)//k for j in range(1,k+1) if (12*j+k-1)//k<=6)
def experiment(q):
    aux=Counter()
    for f in range(12):aux[1+f//q]+=comb(11,f)
    modal=min(k for k in aux if aux[k]==max(aux.values()))
    den=sum(aux.values())
    samples={k:defaultdict(Counter) for k in ('fixed','causal_draw','retrospective')}
    actual=Counter()
    for w in product((-1,1),repeat=12):
        f=sum(a!=b for a,b in zip(w,w[1:])); k=1+f//q; actual[k]+=1
        pre=w[:6];y=w[6]
        samples['fixed'][pre,boundaries(modal)][y]+=den
        samples['retrospective'][pre,boundaries(k)][y]+=den
        for draw,count in aux.items():samples['causal_draw'][pre,boundaries(draw)][y]+=count
    n=sum(actual.values())
    tv=lambda w:sum(abs(Fraction(actual[k],n)-Fraction(w.get(k,0),den)) for k in actual)/2
    exact_draw=sum(Fraction(actual[k],n)*Fraction(aux[k],den) for k in actual)
    assert tv(aux)==0
    print(q,'K_modal',modal,'TV_fix',float(tv({modal:den})),'exact_fix',actual[modal]/n,
          'exact_causal',float(exact_draw))
    for k,obj in samples.items():
        upp=Fraction(sum(max(b.values()) for b in obj.values()),n*den)
        print(k,float(upp))
    assert all(v[-1]==v[1] for v in samples['causal_draw'].values())
if __name__=='__main__':
    experiment(1);experiment(2)
