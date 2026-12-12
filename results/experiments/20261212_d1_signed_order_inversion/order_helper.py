from pathlib import Path
from hashlib import sha256
import numpy as np
from research.token_grammar.wickchoir import read
END=1640995200
H=3600
PAIR=np.triu_indices(8,1)
def ba(y,hit):return 50*(hit[y].mean()+hit[~y].mean())
def ci(y,d,t):
    m=t.astype('datetime64[s]').astype('datetime64[M]')
    a=np.array([[((m==j)&y).sum(),((m==j)&~y).sum(),d[(m==j)&y].sum(),d[(m==j)&~y].sum()] for j in np.unique(m)])
    s=a[np.random.default_rng(20261212).integers(len(a),size=(2000,len(a)))].sum(1)
    return list(np.quantile(50*(s[:,2]/s[:,0]+s[:,3]/s[:,1]),[.025,.975]))
def get(x):
    a=x[:,PAIR[0]];b=x[:,PAIR[1]]
    opposite=(a*b<0);z=np.sign(b)*opposite
    den=opposite.sum(1)
    valid=den>0
    simple=z.sum(1)/np.maximum(den,1)
    w=np.minimum(abs(a),abs(b));wden=(w*opposite).sum(1)
    weighted=(w*z).sum(1)/np.where(valid,wden,1)
    balance=x.sum(1)/np.maximum(abs(x).sum(1),1e-12)
    return np.c_[simple,weighted-simple,balance,valid]
