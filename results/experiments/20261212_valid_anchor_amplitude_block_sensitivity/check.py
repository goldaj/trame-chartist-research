import numpy as np
import cross_input as c
def boot(y,d,b):
    _,idx=np.unique(b,return_inverse=True)
    paired=np.c_[np.bincount(idx,weights=y),np.bincount(idx,weights=~y),
                 np.bincount(idx,weights=d*y),np.bincount(idx,weights=d*~y)]
    nb=len(paired);r=np.random.default_rng(20261212).integers(nb,size=(10000,nb))
    x=paired[r].sum(1)
    assert np.all(x[:,:2]>0)
    return nb, tuple(np.round(np.quantile(50*(x[:,2]/x[:,0]+x[:,3]/x[:,1]),[.05/18,1-.05/18]),6))
def run():
    stash=[]
    def intercept(y,d,t):
        i=len(stash);stash.append(i)
        week=(t//86400+3)//7
        months=t.astype('datetime64[s]').astype('datetime64[M]').astype(int)
        out=[boot(y,d,b) for b in (week,months,months//3)]
        print('corrected',i//3,i%3,out)
        return out[1][1]
    c.ci=intercept;c.go();assert len(stash)==9
if __name__=='__main__':run()
