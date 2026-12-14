from pathlib import Path
from valid_frozen_oracle_reader import load_pool
import numpy as np,json,sys
def weight(y,eligible):
    den=np.bincount(y[eligible].astype(int),minlength=2)
    assert min(den)>0
    return .5/den[y.astype(int)]*eligible
def greedy(R,W,size):
    pick=[];past=np.zeros(R.shape[0],bool)
    A=np.asarray(R,dtype=float)
    for _ in range(size):
        v=(W*~past)@A
        v[pick]=-1.
        j=int(np.argmax(v));pick.append(j);past|=R[:,j]
    return np.array(pick,dtype=int)
def run(h,reg):
    t,Y,V,ids=load_pool(h,reg)
    # Independent of the outcomes, this code must match the published registry admission.
    H=3600 if h=='H' else 86400
    ref=(V[:,0]==Y);E=~ref;W=np.ones(len(Y),bool)
    time=(t-H).astype('datetime64[s]')
    train=(time>=np.datetime64('2017-01-01'))&(time<np.datetime64('2019-01-01'))
    test=(time>=np.datetime64('2019-01-01'))
    w=weight(Y,W);wc=weight(Y,train);we=weight(Y,test)
    r=(V[:,1:]==Y[:,None])&E[:,None]
    n=len(ids);base=float(w@ref);bc=float(wc@ref);be=float(we@ref)
    allpick=greedy(r,w,32)
    devpick=greedy(r,wc,32)
    rng=np.random.default_rng(20261214)
    out=dict(n=len(Y),files_admitted=n,early_n=int(train.sum()),late_n=int(test.sum()),
             base=base,early_base=bc,late_base=be,full_oracle=base+float(w@r.any(axis=1)),
             full_late_oracle=be+float(we@r.any(axis=1)),
             greedy_all_ids=[ids[q] for q in allpick],greedy_early_ids=[ids[q] for q in devpick],rows={})
    for k in (2,4,8,16,32):
        pairs=[rng.choice(n,k,replace=False) for _ in range(128)]
        q=[base+float(w@r[:,J].any(axis=1)) for J in pairs]
        qe=[be+float(we@r[:,J].any(axis=1)) for J in pairs]
        out['rows'][k]={}
        # stats() receives the full pool and shifts expert indices one for the baseline.
        for label,weights,ref_base,selection in [('all',w,base,allpick[:k]),('early',wc,bc,devpick[:k]),('late',we,be,devpick[:k])]:
            hit=r[:,selection].any(axis=1)
            votes=V[:,selection+1].sum(axis=1)
            chose=np.where(2*votes==k,V[:,0],2*votes>k)
            out['rows'][k][label]=dict(oracle=ref_base+float(weights@hit),vote=float(weights@(chose==Y)),
                                       errors_accessible=int((hit&(weights>0)).sum()))
        out['rows'][k].update(rand_all=np.quantile(q,[.025,.5,.975]).tolist(),rand_late=np.quantile(qe,[.025,.5,.975]).tolist())
    return out
if __name__=='__main__':
    a=json.loads(Path(sys.argv[1]).read_text())
    print(json.dumps({h:run(h,a[h]) for h in ('H','D')},indent=2))
