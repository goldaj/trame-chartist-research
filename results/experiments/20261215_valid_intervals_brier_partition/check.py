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

def relation(L):
    d=np.diff(L,axis=1)
    lo,hi=d[:,:,0],d[:,:,1]
    direct=np.where((lo>0)&(hi>0),1,np.where((lo<0)&(hi<0),-1,0))
    scale=np.where((lo<0)&(hi>0),1,np.where((lo>0)&(hi<0),-1,0))
    return np.stack([direct,scale],axis=2).reshape(len(L),4)

def score(y,h):
    return float((h[y].mean()+h[~y].mean())*.5)

def main():
    g=np.array([[[0,5],[1,4],[0,6]],[[0,2],[3,5],[2,4]]],float)
    z=relation(g)
    np.testing.assert_array_equal(z,[[0,-1,0,1],[1,0,-1,0]])
    np.testing.assert_array_equal(relation(g+10),z)
    np.testing.assert_array_equal(relation(g[:,::-1]),-z.reshape(2,2,2)[:,::-1].reshape(2,4))
    f=Path("daily39/private_predictions.npz")
    assert sha256(f.read_bytes()).hexdigest()==REF
    with np.load(f) as z:t,y,p,q=[z[k] for k in ("t","y","prior","additive")]
    assert len(t)==1826 and t.max()<tr.END and np.all(t%tr.DAY==0)
    s,x=read("H1",Path("input"),tr.H1);i=np.searchsorted(s,tr.END);s,x=s[:i],x[:i]
    assert sha256(s.astype("<i8").tobytes()+x.astype("<f8").tobytes()).hexdigest()==PIN
    anchor=t-tr.DAY; A,ok=gather(s,x,anchor)
    assert (A[ok,:,4]>=0).all()
    for i in np.flatnonzero(ok)[::39]:
        j=np.searchsorted(s,anchor[i],side='right')
        a,k=gather(s[:j],x[:j],anchor[i:i+1]);assert k[0]
        np.testing.assert_array_equal(a[0],A[i])
        assert not gather(s[:j-1],x[:j-1],anchor[i:i+1])[1][0]
    A=A.copy();A[~ok]=1
    bars=A[:,24:]
    C=np.c_[np.log(bars[:,-1,3]/bars[:,0,0]),np.log(bars[:,:,1].max(1)/bars[:,:,2].min(1)),
            np.log((1+bars[:,:,4].sum(1))/(1+A[:,:24,4].sum(1)))]
    b=bars.reshape(len(t),3,8,bars.shape[-1])
    L=np.log(np.stack([b[:,:,:,2].min(2),b[:,:,:,1].max(2)],axis=2))
    E=relation(L)
    rev=relation(L[:,::-1])
    np.testing.assert_array_equal(rev,-E.reshape(len(t),2,2)[:,::-1].reshape(len(t),4))
    FS={'trunk':C,'grammar':np.c_[C,E],
      'continuous':np.c_[C,np.diff(L,axis=1).reshape(len(t),4)],'reverse':np.c_[C,rev]}
    R={}; pinned={"2019":{"trunk":[0.5246724365909364,0.2491881194851917,"3ce04ac1618a7cabca682cffda53b2c27f823af2e4e84c71434e7893c3978189"],"grammar":[0.5301568698160837,0.25167687958896795,"bb89793587567c24ee795b84c4a16a2f908d288eaabb113f80f65bd9b254461e"]},"2020":{"trunk":[0.6009478672985782,0.24205651882651308,"5306cb13e2fdfe1fdb054c47c88a03bac591c0d5a715787482396cc1f1373cba"],"grammar":[0.6009478672985782,0.24110124040017736,"d850d46acd9d7610ec170e14ba32745d7cba3887084e08ef68ff73c28a3c940b"]},"2021":{"trunk":[0.5267529892447276,0.24943286117541483,"e2e7433e067f6300b05052c658bb41810b66922ec442184e2b68fced635d5b0b"],"grammar":[0.5407979330649522,0.2498114315576286,"754bb80ba95485476ccbb445bd191e985aa44f5ff49c9bd208f430957de81741"]}}
    for yr in (2019,2020,2021):
        lo,hi=[int(np.datetime64(str(v),'s').astype(int)) for v in (yr,yr+1)]
        train=ok&(t<lo-20*tr.DAY);m=(t>=lo)&(t<hi);ev=m&ok
        yy=y[m];B=(q[m]>p[m])==yy
        _,g=np.unique(t[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
        N=np.c_[np.bincount(g,weights=yy),np.bincount(g,weights=~yy)]
        J=np.random.default_rng(20261215).integers(len(N),size=(1200,len(N)));Q=N[J].sum(1)
        P={"TWIN":q[m]}; freeze={}
        for k,Z in FS.items():
            u0=Z[train]; mu=u0.mean(0); sigma=u0.std(0); keep=sigma>=1e-6
            assert np.any(keep)
            u=(u0[:,keep]-mu[keep])/sigma[keep]
            v=(Z[ev][:,keep]-mu[keep])/sigma[keep]
            b=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y[train]-q[train])/len(u))
            w=q.copy();w[ev]=np.clip(q[ev]+.5*(v@b),0,1);P[k]=w[m]
            freeze[k]={name:sha256(arr.tobytes()).hexdigest() for name,arr in
              [('coeff',b.astype('<f8')),('feature_train',u0.astype('<f8')),('cohort',t[train].astype('<i8'))]}
        np.testing.assert_allclose(P['grammar'],P['reverse'],atol=1e-13)
        H={k:(v>p[m])==yy for k,v in P.items()}
        wt=P['trunk'];wg=P['grammar']
        ht=H['trunk'];hg=H['grammar']
        SW=ht!=hg
        contribution=np.square(wt-yy)-np.square(wg-yy)
        con=contribution.mean()
        month=t[m].astype('datetime64[s]').astype('datetime64[M]')
        weights=np.bincount(g,weights=contribution)
        counts=np.bincount(g)
        ci_brier=np.quantile(weights[J].sum(1)/counts[J].sum(1),[.025,.975]).tolist()
        ba_delta=np.where(yy,.5/yy.sum(),.5/(~yy).sum())*(hg.astype(int)-ht.astype(int))
        rng=np.random.default_rng(20261215)
        witness=np.zeros(512);hit_witness=np.zeros(512)
        for k in np.unique(month):
            for flag in (False,True):
                pool=np.flatnonzero((month==k)&((wt>p[m])==flag))
                n=int(SW[pool].sum())
                if n:
                    for idx in range(len(witness)):
                        j=rng.choice(pool,n,replace=False)
                        witness[idx]+=contribution[j].sum()/len(yy)
                        hit_witness[idx]+=ba_delta[j].sum()
        detail=dict(n_switch=int(SW.sum()), repaired=int(sum(hg&~ht)), harmed=int(sum(ht&~hg)),
                    brier_gain=con,brier_q=ci_brier,
                    contribution_same=contribution[~SW].sum()/len(yy),contribution_switch=contribution[SW].sum()/len(yy),
                    brier_gain_switch_median=float(np.median(witness)),
                    brier_gain_switch_equal_or_better=int(sum(witness>=contribution[SW].sum()/len(yy)-1e-14)),
                    ba_switch_witness_median=float(np.median(hit_witness)),ba_switch_equal_or_better=int(sum(hit_witness>=ba_delta.sum()-1e-14)),
                    oracle_two=score(yy,hg|ht),oracle_three=score(yy,hg|ht|B),
                    oracle_grammar_vs_twin=score(yy,hg|B),oracle_trunk_vs_twin=score(yy,ht|B),
                    repairs_grammar_unique=int(sum(hg&~ht&~B)),repairs_trunk_unique=int(sum(ht&~hg&~B)))
        for label,part in [('same_only',~SW),('switch_only',SW)]:
            v=np.where(part,wg,wt)
            detail[label]={'ba':score(yy,(v>p[m])==yy),'brier':float(np.square(v-yy).mean())}
        np.testing.assert_allclose(detail['contribution_same']+detail['contribution_switch'],con)
        for k in ['grammar','trunk']:
            a,b,c=pinned[str(yr)][k]
            assert abs(a-score(yy,H[k]))<1e-14 and abs(b-np.square(P[k]-yy).mean())<1e-14
            assert c==freeze[k]['coeff']
        def ci(a,b):
            d=a.astype(int)-b.astype(int)
            R=np.c_[np.bincount(g,weights=d*yy),np.bincount(g,weights=d*~yy)]
            return np.quantile(100*(R[J].sum(1)/Q).mean(1),[.025,.975]).tolist()
        scr={}
        for k,v in P.items():
            h=H[k]
            G=np.c_[np.bincount(g,weights=h*yy),np.bincount(g,weights=h*~yy)]
            lower=float(np.quantile((G[J].sum(1)/Q).mean(1),.05))
            scr[k]=dict(lower=lower,ba=score(yy,h),diff_trunk=int(sum(h!=H['trunk'])),brier=float(np.square(v-yy).mean()),
              repaired=int(sum(h&~B)),harmed=int(sum(~h&B)),ci_twin=ci(h,B),
              ci_continuous=ci(h,H['continuous']),diff_continuous=int(sum(h!=H['continuous'])))
        R[str(yr)]=dict(n=int(m.sum()),train=int(train.sum()),active=int(ev.sum()),scores=scr,attribution=detail,freeze=freeze,
          token_count=int(len(np.unique(E[ev],axis=0))), zero_margin_pairs=int(sum(np.any(E[ev]==0,axis=1))))
    print(json.dumps(dict(source_pin=PIN,baseline_pin=REF,results=R),indent=2))
if __name__=="__main__":main()
