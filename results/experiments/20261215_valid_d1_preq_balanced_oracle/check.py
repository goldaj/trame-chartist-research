from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np

def load(f,blob):
    s=Path(f).read_bytes()
    assert sha1(f'blob {len(s)}\0'.encode()+s).hexdigest()==blob
    return s.decode()
def stamp(y):
    return int(np.datetime64(str(y),'s').astype('int64'))

def calibrate(t,y,p):
    med=np.full(len(p),.5)
    sup=med.copy()
    for i in range(len(t)):
        h0=max(0,i-90)
        if i-h0==90:
            med[i]=np.median(p[h0:i])
        end=min(i,np.searchsorted(t,t[i]-86400,side='right'))
        if end<90:continue
        zz=y[end-90:end]
        assert t[end-1]<=t[i]-86400
        if not (zz.any() and (~zz).any()):continue
        pp=p[end-90:end]
        options=(.5,.475,.525,.45,.55)
        def utility(v):
            return round(float(.5*((pp[zz]>v).mean()+(pp[~zz]<=v).mean())),12)
        sup[i]=max(options,key=utility)
    return med,sup

def inspect(t,y,p,twin):
    M=t.astype('datetime64[s]').astype('datetime64[M]')
    years=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
    med,sup=calibrate(t,y,p)
    cut=y.copy()
    cut[len(y)//2:]^=True
    a,b=calibrate(t,cut,p)
    np.testing.assert_array_equal(med,a)
    np.testing.assert_array_equal(sup[:len(y)//2+1],b[:len(y)//2+1])
    modes={'native':p>.5,'median':p>med,'supervised':p>sup,'TWIN':twin}
    out={}
    for v in ('union',int(years[0]),int(years[-1])):
        m=np.ones(len(y),bool) if v=='union' else years==v
        jj=y[m];mo=M[m]
        groups=np.array([mo==c for c in np.unique(mo)])
        u=np.random.default_rng(20261215).integers(len(groups),size=(2000,len(groups)))
        boot=lambda d:np.quantile(50*((groups@(d*jj))[u].sum(1)/(groups@jj.astype(int))[u].sum(1)+(groups@(d*~jj))[u].sum(1)/(groups@(~jj).astype(int))[u].sum(1)),[.025,.975]).tolist()
        ba=lambda h:50*(h[jj].mean()+h[~jj].mean())
        pp=p[m]; pair=pp[jj,None]-pp[~jj][None,:]
        out[str(v)]=dict(n=int(m.sum()),auc=float(((pair>0)+.5*(pair==0)).mean()),scores={})
        for name,z in modes.items():
            h=z[m]==jj
            d=h.astype(int)-(twin[m]==jj)
            out[str(v)]['scores'][name]=dict(ba=ba(h),fraction_up=float(z[m].mean()),repaired=int(sum(d==1)),
                    harmed=int(sum(d==-1)),delta_vs_twin_ci=boot(d),delta_vs_native_ci=boot(h.astype(int)-(modes['native'][m]==jj)))
    return out

def compare(a,b):
    t,y,ref,pa=a
    assert np.array_equal(t,b[0]) and np.array_equal(y,b[1]) and np.array_equal(ref,b[2])
    pb=b[3]; wt=np.where(y,50/y.sum(),50/(~y).sum())
    ba=lambda hit:float(wt@hit)
    modes={'native':np.array([pa>.5,pb>.5]),'median':np.array([pa>calibrate(t,y,pa)[0],pb>calibrate(t,y,pb)[0]])}
    m=t.astype('datetime64[s]').astype('datetime64[M]')
    grp=[np.flatnonzero((m==mm)&(ref==s)) for mm in np.unique(m) for s in (False,True)]
    N=512;rng=np.random.default_rng(20261215)
    shifts=[rng.integers(1,len(k),N) if len(k)>1 else np.zeros(N,int) for k in grp]
    H=ref==y
    out={'n':len(y),'TWIN':ba(H),'false_TWIN':int(sum(~H))}
    for key,v in modes.items():
        any_flip=(v!=ref).any(axis=0)
        both=(v!=ref).all(axis=0)
        union=any_flip&~H
        pred=ref^both
        agree=(v==ref).all(axis=0)
        V=np.zeros(N)
        for ii,offset in zip(grp,shifts):
            if not len(ii):continue
            u=any_flip[ii];w=(wt*(~H))[ii]
            for k,shift in enumerate(offset):
                z=np.roll(u,shift);assert z.sum()==u.sum()
                V[k]+=z@w
        assert np.ptp(V)>0
        out[key]=dict(oracle=ba(H|union),repairs=int(sum(union)),both_repair=int(sum(both&~H)),
            agreement_all_n=int(agree.sum()),agreement_all_accuracy=float(H[agree].mean()),
            agreement_model_score=ba(pred==y),agreement_model_bascule=int(sum(both)),
            agreement_model_harm=int(sum(both&H)),witness=np.quantile(V+ba(H),[.025,.5,.975]).tolist(),
            witness_ge=int(sum(V+ba(H)>=ba(H|union)-1e-12)),excess=float(wt@union-np.median(V)))
    return out

def go():
    base=load(sys.argv[1],'10c6180e85ec6d893f128f902da9568d4825835b')
    exact=load(sys.argv[2],'db398c6201313831583e1eb98004c5a69d975803')
    exact=exact.replace("def evaluate(","def sparse_online(t,h,X,y,W,test,valid,kind):\n    rows=np.r_[0,np.arange(X.shape[1]-4,X.shape[1])] if kind=='transition' else np.arange(5) if kind=='shape' else np.array([0])\n    assert len(rows)==len(set(rows)) and max(rows)<X.shape[1]\n    sel=np.flatnonzero(test)\n    out=np.full((len(t),4),.25); M=W.copy();ptr=0;n=0\n    for i,j in enumerate(sel):\n        while ptr<i and t[sel[ptr]]<=t[j]-h:\n            k=sel[ptr];ptr+=1\n            assert k<j and t[k]<=t[j]-h\n            if not valid[k]:continue\n            pp=probabilities(X[k]@M)\n            pp[y[k]]-=1\n            M[rows]-=.01/np.sqrt(1+n/256)*(np.outer(X[k,rows],pp)+.01*M[rows])\n            n+=1\n        if valid[j]:out[j]=probabilities(X[j]@M)\n    other=np.setdiff1d(np.arange(X.shape[1]),rows)\n    np.testing.assert_array_equal(M[other],W[other])\n    np.testing.assert_allclose(out.sum(1),1)\n    return out,n\n\n"+"def evaluate(")
    trigger="        S['prior_counts']="
    assert exact.count(trigger)==1
    exact=exact.replace(trigger,"        S.update({k:sparse_online(t,h,X,to,W,test,valid,k) for k in ('bias','shape','transition')})\n"+trigger)
    trigger="            out[str(label)]=dict("
    assert exact.count(trigger)==1
    exact=exact.replace(trigger,"            a=S['transition'][0][m].argmax(1)==x\n            b=S['shape'][0][m].argmax(1)==x\n            d=a.astype(int)-b\n            tv=(q[m]>p[m])==yy\n            O['transition_vs_shape']={'diff_points':100*float(d.mean()),'ci':boot(100*d)}\n            O['TWIN']={'grouped_direction_ba':float((tv[yy].mean()+tv[~yy].mean())*.5)}\n"+trigger)
    tag="grouped_direction_ba=float"
    assert exact.count(tag)==1
    exact=exact.replace(tag,"sign_ll=float(-np.log(np.where(yy,z[:,2:].sum(1),z[:,:2].sum(1))).mean()),"+tag)
    trigger='        R[name]='
    assert exact.count(trigger)==1
    exact=exact.replace(trigger,"        TRACE[name]=(t[test],y[test],q[test]>p[test],S['decaying'][0][test,2:].sum(1))\n"+trigger)
    env={'__name__':'__replay__'}
    exec(base,env)
    c,a=env['read']('H1',Path('input'),3600)
    k=c<stamp(2022);c,a=c[k],a[k]
    assert sha256(c.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()==env['PIN']
    out={}
    for start in (2018,2020):
        end=start+2
        test_jan=stamp(start)
        lim=stamp(end)
        ns={'__name__':'__replay__'}
        exec(base,ns)
        ns.update(START=test_jan,END=lim)
        original=ns['load_all']
        coverage={}
        def one_year(which,c0,a0):
            t,h,y,q,p,test,ok,train,F,amp,ao=original(which,c0,a0)
            coverage.update(total=int(test.sum()),scored=int((test&ao).sum()))
            train=train&(t>=stamp(2017))
            test=test&ao
            assert np.all(t[test]>=test_jan) and np.all(t[train]<test_jan-h)
            assert np.all(t[train]>=stamp(2017)) and np.all(t<lim)
            assert len(np.intersect1d(t[test],t[train]))==0
            return t,h,y,q,p,test,ok,train,F,amp,ao
        ns['load_all']=one_year
        assert exact.count("('union',2020,2021)")==1
        g={'__name__':'__replay__','TRACE':{},'inspect':inspect}
        exec(exact.replace("('union',2020,2021)",str(('union',start,start+1))),g)
        g['selftest']()
        k=c<lim
        result=g['evaluate'](ns,'D1',c[k],a[k])
        out[str(start)]=dict(coverage=coverage,result=compare(g['TRACE']['intervals'],g['TRACE']['signed_volume']))
    print(json.dumps(out,indent=2))
if __name__=='__main__':go()
