import json
from itertools import combinations
import numpy as np
x=np.arange(-3,3.01,.25)
sig=lambda z:1/(1+np.exp(-z))
D={}
for name,aux,cross in [('fixed',np.full(len(x),.2),0.),('varying',.2+.9*x,0.),
                       ('plus',.2+.9*x,1.2),('minus',.2+.9*x,-1.2)]:
    a=np.c_[x*0,aux,.4*x,.4*x+aux+cross*x]
    w=np.exp(a-a.max(axis=1,keepdims=True));w/=w.sum(axis=1,keepdims=True)
    total=w[:,2:].sum(1)
    g=np.log(total)-np.log(w[:,:2].sum(1))
    Y0=w[:,1]/w[:,:2].sum(1)
    Y1=w[:,3]/w[:,2:].sum(1)
    exact=.4*x+np.logaddexp(0,aux+cross*x)-np.logaddexp(0,aux)
    np.testing.assert_allclose(g,exact,atol=2e-15,rtol=0)
    pairs=[(i,j) for i,j in combinations(range(len(x)),2) if total[i]>total[j]]
    D[name]=dict(max_excursion=float(np.max(abs(total-sig(.4*x)))),conditional_range_y0=float(np.ptp(Y0)),
         conditional_range_y1=float(np.ptp(Y1)),max_curvature_discrete=float(np.max(abs(np.diff(g,2)))),
         ranking_inversions=len(pairs),first_inverse=[[float(x[i]),float(total[i])] for i in pairs[0]] if pairs else None)
assert D['fixed']['max_excursion']<1e-14 and D['varying']['max_excursion']<1e-14
assert D['varying']['conditional_range_y0']>.8 and D['plus']['max_curvature_discrete']>.001 and D['minus']['ranking_inversions']>0
print(json.dumps(dict(n=len(x),results=D),indent=2))
