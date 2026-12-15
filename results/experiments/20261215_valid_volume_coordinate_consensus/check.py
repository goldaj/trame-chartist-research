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

def ranks(a,x):
    g=np.sort(a)
    return (np.searchsorted(g,x,'left')+np.searchsorted(g,x,'right'))/(2*len(g))

def main():
    aa=np.array([1.,2.,2.,3.]);vv=np.array([0.,1.,2.,3.,4.]);
    np.testing.assert_array_equal(ranks(aa,vv),[0,.125,.5,.875,1])
    np.testing.assert_array_equal(ranks(aa*7+3,vv*7+3),ranks(aa,vv))
    assert np.all(ranks(np.ones(5),np.ones(7))==.5)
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
    paired=X[:,3].astype(bool) & ok
    F={'common':X[:,:5],'crossing':X[:,:9],'fixed':np.c_[X[:,:5],X[:,9:13]],
       'inverse':np.c_[X[:,:5],X[:,13:17]]}
    R={}
    for yr in (2019,2020,2021):
        lo,hi=[int(np.datetime64(str(v),'s').astype(int)) for v in (yr,yr+1)]
        train=ok&(t<lo-20*tr.DAY);m=(t>=lo)&(t<hi);ev=m&ok
        yy=y[m];B=(q[m]>p[m])==yy
        _,g=np.unique(t[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
        N=np.c_[np.bincount(g,weights=yy),np.bincount(g,weights=~yy)]
        J=np.random.default_rng(20261215).integers(len(N),size=(1200,len(N)));Q=N[J].sum(1)
        P={"TWIN":q.copy()}
        for name,f in [('common',F['common'])]:
            w=q.copy();w[ev]=tr.fit(f,q,y,train,ev);P[name]=w
        scales={}
        f=F['common']
        r=np.stack([ranks(a[train],a) for a in f.T],axis=1)
        wins={};collisions={}
        for n in (5,9):
            gg=np.minimum(np.floor(n*r),n-1);G=gg.copy();K=(n-1)//2
            cc=[]
            for col in (0,2):
                v0=f[:,col];G[:,col]=0; sign=np.sign(v0)
                for k0 in (-1,1):
                    known=abs(v0[train&(sign==k0)])
                    if not len(known):
                        gg[:,col]=G[:,col]=0;break
                    Qrank=ranks(known,abs(v0[sign==k0]))
                    G[sign==k0,col]=k0*(1+np.minimum(np.floor(K*Qrank),K-1))
                if np.any(G[:,col]!=0):
                    np.testing.assert_array_equal(np.sign(G[:,col]),sign)
                a0=gg[ev&(sign<0),col];b0=gg[ev&(sign>0),col]
                edge=np.intersect1d(a0,b0);cc.append(int(np.isin(gg[ev&(sign!=0),col],edge).sum()))
            name={5:'five',9:'nine'}[n];wins[name]=gg;wins[name+'_signed']=G;collisions[name]=cc
            P1=gg.copy();P1[:,0]=G[:,0]
            V1=gg.copy();V1[:,2]=G[:,2]
            wins[name+'_px']=P1
            wins[name+'_vol']=V1
        maps={}
        for key in ('nine','nine_vol'):
            Z=wins[key].copy()
            classes, inv=np.unique(Z[:,2],return_inverse=True)
            freq=np.bincount(inv[train],minlength=len(classes))
            coord=(np.cumsum(freq)-freq/2)/freq.sum()
            assert np.all(np.diff(coord[freq>0])>0)
            assert np.array_equal(Z[:,2],classes[inv])
            maps[key]=dict(train_category_counts=freq.tolist(),eval_unseen=int(sum(freq[inv[ev]]==0)))
            Z[:,2]=coord[inv]
            np.testing.assert_array_equal(Z[:,[0,1,3,4]],wins[key][:,[0,1,3,4]])
            wins[key+'_emp']=Z
        freeze={}
        for k,Z in [('normalized',f),*wins.items()]:
            u0=Z[train]; mu=u0.mean(0); sigma=u0.std(0); keep=sigma>=1e-6
            assert np.any(keep)
            u=(u0[:,keep]-mu[keep])/sigma[keep]
            v=(Z[ev][:,keep]-mu[keep])/sigma[keep]
            np.testing.assert_allclose(u.std(0),1,atol=1e-12)
            b=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y[train]-q[train])/len(u))
            w=q.copy();w[ev]=np.clip(q[ev]+.5*(v@b),0,1);P[k]=w
            if k=='nine_vol':
                freeze=dict(coefficients_sha256=sha256(b.astype('<f8').tobytes()).hexdigest(),cohort_sha256=sha256(t[train].astype('<i8').tobytes()).hexdigest(),encoding_sha256=sha256(Z[train].astype('<f8').tobytes()).hexdigest())
            scales[k]=dict(fields=f.shape[1],active=int(sum(keep)))
        def ci(a,b):
            d=a.astype(int)-b.astype(int)
            R=np.c_[np.bincount(g,weights=d*yy),np.bincount(g,weights=d*~yy)]
            return np.quantile(100*(R[J].sum(1)/Q).mean(1),[.025,.975]).tolist()
        def lower(h):
            R=np.c_[np.bincount(g,weights=h*yy),np.bincount(g,weights=h*~yy)]
            return float(np.quantile((R[J].sum(1)/Q).mean(1),.05))
        pv,pa=P['nine_vol'][m],P['nine_vol_emp'][m]
        up=q[m]>p[m]; v=pv>p[m]; a=pa>p[m]
        select=(v!=up)&(a==v)
        new=q.copy();new[m]=np.where(select,.5*(pv+pa),q[m])
        np.testing.assert_array_equal(new[m]>p[m],np.where(select,v,up))
        P['consensus']=new
        ba=lambda h: float((np.mean(h[yy])+np.mean(h[~yy]))*.5)
        vv=v==yy;aa=a==yy
        delta=np.where(yy,.5/yy.sum(),.5/(~yy).sum())*(vv.astype(int)-B.astype(int))
        observed=delta[select].sum()
        quarter=t[m].astype('datetime64[s]').astype('datetime64[M]').astype(int)%12//3
        rng=np.random.default_rng(20261215)
        boot=np.zeros(512);budget=np.zeros(len(select),bool)
        for k in range(4):
            for flag in (False,True):
                pool=np.flatnonzero((v!=up)&(quarter==k)&(up==flag))
                n=int(select[pool].sum())
                if n:
                    rank=pool[np.argsort(-abs(pv[pool]-p[m][pool]),kind='stable')]
                    budget[rank[:n]]=True
                    for i in range(len(boot)):
                        boot[i]+=delta[rng.choice(pool,n,replace=False)].sum()
        detail=dict(repairs_unique_emp=int(sum(aa&~B&~vv)),repairs_unique_ord=int(sum(vv&~B&~aa)),
                    all_oracle=ba(B|vv|aa),power_two_ordinal=ba(B|vv),power_two_empirical=ba(B|aa),
                    used=int(select.sum()),budget_score=ba(np.where(budget,vv,B)),
                    witness_median=float(ba(B)+np.median(boot)),witness_equal_or_better=int(sum(boot>=observed-1e-14)))
        scr={}
        H={k:(v[m]>p[m])==yy for k,v in P.items()}
        for k,v in P.items():
            h=H[k]
            scr[k]=dict(ba=float((h[yy].mean()+h[~yy].mean())/2),brier=float(np.square(v[m]-yy).mean()),
                repaired=int(sum(h&~B)),harmed=int(sum(~h&B)),lower_onesided_95=lower(h),oracle_two=float(.5*((h|B)[yy].mean()+(h|B)[~yy].mean())),different_direction_vs_normalized=int(sum(h!=H['normalized'])),ci_twin=ci(h,B),ci_normalized=ci(h,H['normalized']), vs_global_flips=int(sum(h!=H[k.split('_')[0]])) if ('_' in k and k.split('_')[-1] in ('signed','px','vol')) else None, ci_global=ci(h,H[k.split('_')[0]]) if ('_' in k and k.split('_')[-1] in ('signed','px','vol')) else None)
        geometry={}
        for key in ('nine','nine_vol'):
            a,b=H[key+'_emp'],H[key]
            geometry[key]=dict(ci_ordinal=ci(a,b),changed=int(sum(a!=b)),repaired=int(sum(a&~b)),harmed=int(sum(~a&b)),**maps[key])
        R[str(yr)]=dict(n=int(m.sum()),train=int(train.sum()),active=int(ev.sum()),
             both_segmented=int(paired[ev].sum()),different_clock=int(sum(np.any(X[ev,5:9]!=X[ev,13:17],axis=1))),freeze=freeze,consensus=detail,geometry=geometry,interactions={q:100*(scr[q+'_signed']['ba']-scr[q+'_px']['ba']-scr[q+'_vol']['ba']+scr[q]['ba']) for q in ('five','nine')},scales=scales,merged_sign_origins_by_column=collisions,scores=scr)
    assert abs(R['2020']['scores']['normalized']['ba']-.5975233144779086)<1e-12
    assert abs(R['2021']['scores']['normalized']['ba']-.543201345911194)<1e-12
    assert abs(R['2020']['scores']['five']['ba']-.5734291392753401)<1e-12
    assert abs(R['2021']['scores']['nine']['ba']-.5568407138136153)<1e-12
    print(json.dumps(dict(source_pin=PIN,baseline_pin=REF,results=R),indent=2))
if __name__=="__main__":main()
