from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
PIN="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
REF="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"

def gather(t,x,anchor):
    k=anchor[:,None]+tr.H1*np.arange(-47,1)
    j=np.minimum(np.searchsorted(t,k),len(t)-1)
    return x[j],(t[j]==k).all(1)

def cut(v,w,h):
    j=np.flatnonzero(np.abs(np.cumsum(v[:23]-w[:23]))>h)
    return int(j[0]+1) if h>0 and len(j) else 0
def shape(rows,k):
    def measure(a):
        return np.log(a[-1,3]/a[0,0]),np.log(a[:,1].max()/a[:,2].min())
    a,b=measure(rows[:k]);c,d=measure(rows[k:])
    return [a,c,b-d,a/k-c/(24-k)]

def token(rows):
    prev,day=rows[:24],rows[24:]
    o,c=np.log(rows[:,[0,3]]).T
    v=c[24:]-o[24:];w=c[:24]-o[:24]
    h=np.max(abs(np.cumsum(w))); k=cut(v,w,h); j=cut(v,w[::-1],h)
    g=[np.log(day[-1,3]/day[0,0]),np.log(day[:,1].max()/day[:,2].min()),
       np.log((1+sum(day[:,4]))/(1+sum(prev[:,4]))),float(bool(k and j)),h]
    return np.r_[g,shape(day,k),shape(day,12),shape(day,j)] if k and j else np.r_[g,np.zeros(12)]

def main():
    w=np.zeros(24);w[0]=1;v=np.zeros(24);v[2]=-1.5
    h=np.max(abs(np.cumsum(w)))
    assert cut(v,w,h)==3 and cut(v,w[::-1],h)==3
    v[3:]=75;assert cut(v,w,h)==3
    v[:]=0;v[0]=1.25
    assert cut(v,w,h)==0 and cut(v,w[::-1],h)==1
    f=Path("daily39/private_predictions.npz");assert sha256(f.read_bytes()).hexdigest()==REF
    with np.load(f) as z:t,y,p,q=[z[k] for k in ("t","y","prior","additive")]
    assert len(t)==1826 and t.max()<tr.END and np.all(t%tr.DAY==0)
    s,x=read("H1",Path("input"),tr.H1);i=np.searchsorted(s,tr.END);s,x=s[:i],x[:i]
    assert sha256(s.astype("<i8").tobytes()+x.astype("<f8").tobytes()).hexdigest()==PIN
    anchor=t-tr.DAY;A,ok=gather(s,x,anchor)
    assert (A[ok,:,4]>=0).all()
    for i in np.flatnonzero(ok)[::39]:
        j=np.searchsorted(s,anchor[i],side="right")
        a,k=gather(s[:j],x[:j],anchor[i:i+1]);assert k[0]
        np.testing.assert_array_equal(a[0],A[i])
        assert bool(gather(s[:j-1],x[:j-1],anchor[i:i+1])[1][0]) is False
    X=np.stack([token(a) if k else np.zeros(17) for a,k in zip(A,ok)])
    f=X[:,:5]
    born=np.zeros(len(t),bool);alt=q.copy();base=q>p
    def stamp(v):return int(np.datetime64(str(v),'s').astype(int))
    for yr in (2018,2019,2020,2021):
        lo,hi=stamp(yr),stamp(yr+1)
        train=ok&(t<lo-20*tr.DAY);ev=ok&(t>=lo)&(t<hi)
        z=f[train]; mu=z.mean(0); sig=z.std(0);keep=sig>=1e-6
        U=(z[:,keep]-mu[keep])/sig[keep];V=(f[ev][:,keep]-mu[keep])/sig[keep]
        beta=np.linalg.solve(U.T@U/len(U)+.1*np.eye(U.shape[1]),U.T@(y[train]-q[train])/len(U))
        alt[ev]=np.clip(q[ev]+.5*(V@beta),0,1);born[ev]=True
    other=alt>p
    dis=(base!=other)&born
    x=np.c_[abs(q-p),abs(alt-p),base.astype(float)]
    res={}
    assert 2*.55-1 < 2*.6-1 and 2*.45-1 > 2*.4-1
    for yr in (2020,2021):
        lo,hi=stamp(yr),stamp(yr+1);m=(t>=lo)&(t<hi)
        train=dis&(t<lo-20*tr.DAY)
        assert train.any() and np.max(t[train])<lo-20*tr.DAY and np.min(t[train])>=stamp(2018)
        gain=(2*(other[train]==y[train]).astype(int)-1)
        U=x[train];mu=U.mean(0);sd=np.maximum(U.std(0),1e-6);U=(U-mu)/sd
        delta=np.linalg.solve(U.T@U/len(U)+.1*np.eye(U.shape[1]),U.T@(gain-gain.mean())/len(U))
        signal=gain.mean()+(x-mu)@ (delta/sd)
        yy=y[m];basehit=base[m]==yy
        _,g=np.unique(t[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
        N=np.c_[np.bincount(g,weights=yy),np.bincount(g,weights=~yy)]
        J=np.random.default_rng(20261215).integers(len(N),size=(1200,len(N)));Q=N[J].sum(1)
        all_train=ok&(t<lo-20*tr.DAY)
        assert np.any(y[all_train]) and np.any(~y[all_train])
        pi=float(y[all_train].mean())
        threshold=2*np.where(other,pi,1-pi)-1
        opt=dis&(signal>threshold)
        ii=np.flatnonzero(dis&m);k=int((opt&m).sum())
        chosen=ii[np.argsort(-signal[ii],kind='stable')[:k]]
        matched=np.zeros(len(t),bool);matched[chosen]=True
        assert int(matched.sum())==k
        rows={}
        for name,sw in dict(twin=np.zeros(len(t),bool),normalized=born,frequency=dis&(gain.mean()>0),
            margin=dis&(x[:,1]>x[:,0]),router=dis&(signal>0),weighted=opt,matched_budget=matched,oracle=dis&(other==y)).items():
            pp=np.where(sw,alt,q)[m];hit=(pp>p[m])==yy;d=hit.astype(int)-basehit
            R=np.c_[np.bincount(g,weights=d*yy),np.bincount(g,weights=d*~yy)]
            rows[name]=dict(ba=float((hit[yy].mean()+hit[~yy].mean())/2),
                brier=None if name=='oracle' else float(np.mean((pp-yy)**2)),
                flips=int((sw[m]&dis[m]).sum()),repaired=int(sum(d==1)),harmed=int(sum(d==-1)),
                ci=np.quantile(100*(R[J].sum(1)/Q).mean(1),[.025,.975]).tolist())
        assert abs(rows['normalized']['ba']-{2020:.5975233144779086,2021:.543201345911194}[yr])<1e-12
        assert abs(rows['router']['ba']-{2020:.5736278856443968,2021:.5569759057862165}[yr])<1e-12
        assert rows['router']['flips']=={2020:3,2021:16}[yr]
        res[yr]=dict(n=int(sum(m)),train_disagreements=int(sum(train)),train_favouring_normalized=int(sum(gain>0)),
            monitor_disagreements=int(sum(m&dis)),train_positive_share=pi,different_rule_decisions=int(sum(m&dis&(opt!=(signal>0)))),scores=rows)
    n21=np.array([178,187])
    res['oracle_budgets_2021']={}
    for k,ba,nrep in [('core',.6089947725770595,19),('controls',.6144775581325482,21),('all',.6144775581325482,21)]:
        slack=ba-.6
        res['oracle_budgets_2021'][k]=dict(ba=ba,repairs=nrep,
            max_if_errors_cheapest=int(np.floor(slack*2*max(n21))),max_if_errors_dearest=int(np.floor(slack*2*min(n21))))
    print(json.dumps(res,indent=2))
if __name__=="__main__":main()
