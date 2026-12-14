from pathlib import Path
import hashlib,json,numpy as np

def load(path,h):
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==h
    return np.load(path)

def runs(a):
    s=np.zeros(a.shape[0],dtype=int);m=s.copy()
    for x in a.T:
        s=np.where(x,s+1,0);m=np.maximum(m,s)
    return m

def main():
    H=load('exotic54/private_predictions.npz','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546')
    D=load('daily39/private_predictions.npz','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383')
    h=H['t'].astype('int64')-3600;t=D['t'].astype('int64')-86400
    assert len(t)==1826 and len(h)==43800 and np.all(t%86400==0) and np.all(np.diff(h)>0)
    assert max(h.max(),t.max())<1640995200
    q=D['additive']>D['prior'];y=D['y'].astype(bool);p=H['cut']>H['prior']
    assert runs(np.array([[True,False,True],[True,True,False]])).tolist()==[1,2]
    targets=t[:,None]-np.arange(25,1,-1)*3600
    assert (targets+3600<t[:,None]).all()
    z=np.clip(np.searchsorted(h,targets),0,len(h)-1)
    complete=(h[z]==targets).all(axis=1)
    votes=p[z];maj=votes.sum(axis=1)>12
    a=votes==maj[:,None];qualified=complete&(a.sum(axis=1)>=16)
    opp=qualified&(q!=maj)
    hit=opp&(runs(a)>=8)
    w=.5/np.bincount(y.astype(int))[y.astype(int)]
    wrong=q!=y;basis=float(w[~wrong].sum())
    impact=np.where(wrong,w,-w)
    def score(m):
        return dict(n=int(m.sum()),repairs=int((m&wrong).sum()),harms=int((m&~wrong).sum()),
                    score=basis+float(impact[m].sum()),perfect=basis+float(w[m&wrong].sum()))
    rng=np.random.default_rng(20261214);null=[]
    a0=a[opp];v=impact[opp]
    for _ in range(256):
        order=np.argsort(rng.random(a0.shape),axis=1)
        null.append(v[runs(np.take_along_axis(a0,order,axis=1))>=8].sum())
    _,month=np.unique(t.astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    s=np.stack([np.bincount(month,weights=(y==j)) for j in (False,True)])
    g=np.stack([np.bincount(month,weights=(y==j)*hit*np.where(wrong,1.,-1.)) for j in (False,True)])
    ix=rng.integers(s.shape[1],size=(1024,s.shape[1]))
    boot=.5*(g[:,ix].sum(axis=-1)/s[:,ix].sum(axis=-1)).sum(axis=0)
    return dict(n=len(t),complete=int(complete.sum()),histogram_qualified=int(qualified.sum()),
                order_qualified=int((qualified&(runs(a)>=8)).sum()),twin=basis,histogram=score(opp),
                order=score(hit),permutation_q=np.quantile(null,[.025,.5,.975]).tolist(),
                candidate_delta_ci=np.quantile(boot,[.025,.975]).tolist())
if __name__=='__main__':print(json.dumps(main(),indent=2))
