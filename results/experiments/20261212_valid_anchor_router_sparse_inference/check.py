from itertools import product
from math import comb
import numpy as np
import router_input as r

def exact(y,d,t):
    weights=np.where(y,int((~y).sum()),int(y.sum()))
    months=t.astype('datetime64[s]').astype('datetime64[M]')
    weeks=(t//86400+3)//7
    changed=d!=0
    assert len(d)==17520 and (d==1).sum()==6 and (d==-1).sum()==2
    coeff=[int((d[months==m]*weights[months==m]).sum()) for m in np.unique(months[changed])]
    assert len(coeff)<=8
    obs=sum(coeff)
    vals=[sum(s*b for s,b in zip(signs,coeff)) for signs in product((-1,1),repeat=len(coeff))]
    loo=np.array([r.ba(y[months!=m],d[months!=m]) for m in np.unique(months)])
    print('months',len(coeff),'weeks',len(np.unique(weeks[changed])),
          'score_ge',sum(v>=obs for v in vals),'randomizations',len(vals),
          'LOMO range',float(loo.min()),float(loo.max()),'positive LOMO',int((loo>0).sum()))
def run():
    old_ci=r.ci
    observed=[]
    def record(y,d,t):
        observed.append((y,d,t))
        return old_ci(y,d,t)
    r.ci=record
    r.run()
    assert len(observed)==15 # five arms in frozen script, each with three periods
    exact(*observed[9]) # fresh, full MONITOR; binned only here
    print('naive one-sided exact tail',sum(comb(8,k) for k in range(6,9))/2**8)
if __name__=='__main__':run()
