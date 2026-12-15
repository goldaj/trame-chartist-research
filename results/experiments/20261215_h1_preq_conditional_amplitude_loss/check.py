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

def fusion(t,y,tok,q,p,S,count):
    qq=np.clip(q,1e-8,1-1e-8); pp=np.clip(p,1e-8,1-1e-8)
    d=np.log(qq/(1-qq))-np.log(pp/(1-pp))
    rc=1/(1+np.exp(-d))
    np.testing.assert_array_equal(rc>.5, q>p)
    def join(v,z):
        A=v.reshape(-1,2,2); B=A/A.sum(2,keepdims=True)
        J=(B*np.c_[1-z,z][:,:,None]).reshape(-1,4)
        np.testing.assert_allclose(J[:,2:].sum(1),z)
        return J
    base=np.broadcast_to(count+1,(len(t),4))
    P={'amplitude_train':join(base,qq),'CUT_frozen':join(S['frozen'],qq),'CUT_online':join(S['decaying'],qq),
       'CUT_condamp':join(S['condamp'],qq),'recentred_frozen':join(S['frozen'],rc),'recentred_online':join(S['decaying'],rc),**S}
    idx=np.arange(len(t)); M=t.astype('datetime64[s]').astype('datetime64[M]')
    A=np.array([M==m for m in np.unique(M)])
    ids=np.random.default_rng(20261215).integers(len(A),size=(2000,len(A)))
    sizes=(A.sum(1))[ids].sum(1)
    f=P['CUT_frozen'];h0=f.argmax(1)==tok;L0=-np.log(f[idx,tok])
    ci=lambda delta:np.quantile((A@delta)[ids].sum(1)/sizes,[.025,.975]).tolist()
    out={}
    for k,j in P.items():
        pred=j.argmax(1); ok=pred==tok
        z=j[:,2:].sum(1)
        loss=-np.log(j[idx,tok]); ls=-np.log(np.where(y,z,1-z))
        decision=(q>p) if k not in S else (z>.5)
        hit=(decision==y)
        out[k]=dict(top1=float(ok.mean()),logloss=float(loss.mean()),sign_logloss=float(ls.mean()),
                 conditional_logloss=float((loss-ls).mean()),top1_delta_ci=ci(100*(ok.astype(int)-h0)),
                 logloss_gain_ci=ci(L0-loss),direction_ba=float(50*(hit[y].mean()+hit[~y].mean())),
                 mode_changes_vs_native_dir=int(sum((pred>=2)!=decision)))
    U=P['CUT_online'];V=P['CUT_condamp']
    v=-np.log(V[idx,tok]);u=-np.log(U[idx,tok])
    dd=(V.argmax(1)==tok).astype(int)-(U.argmax(1)==tok)
    out['conditional_vs_complete']=dict(top1_delta_points=100*float(dd.mean()),top1_delta_ci=ci(100*dd),
     logloss_gain=float((u-v).mean()),logloss_gain_ci=ci(u-v))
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
    exact=exact.replace(trigger,"            a=S['transition'][0][m].argmax(1)==x\n            b=S['shape'][0][m].argmax(1)==x\n            d=a.astype(int)-b\n            tv=(q[m]>p[m])==yy\n            O['transition_vs_shape']={'diff_points':100*float(d.mean()),'ci':boot(100*d)}\n            O['CUT']={'grouped_direction_ba':float((tv[yy].mean()+tv[~yy].mean())*.5)}\n"+trigger)
    tag="grouped_direction_ba=float"
    assert exact.count(tag)==1
    exact=exact.replace(tag,"sign_ll=float(-np.log(np.where(yy,z[:,2:].sum(1),z[:,:2].sum(1))).mean()),"+tag)
    trigger='        R[name]='
    assert exact.count(trigger)==1
    exact=exact.replace(trigger,"        TRACE[name]=fusion(t[test],y[test],to[test],q[test],p[test],{k:S[k][0][test] for k in ('frozen','decaying','condamp')},np.bincount(to[train],minlength=4))\n"+trigger)
    exact=exact.replace("def evaluate(","def amponly(t,h,X,y,W,test,valid):\n    sel=np.flatnonzero(test)\n    out=np.full((len(t),4),.25); M=W.copy();n=0;ptr=0\n    assert np.all(np.diff(t)>0)\n    for i,j in enumerate(sel):\n        while ptr<i and t[sel[ptr]]<=t[j]-h:\n            k=sel[ptr];ptr+=1\n            if not valid[k]:continue\n            p0=int(y[k])//2\n            sl=slice(2*p0,2*p0+2)\n            v=probabilities(X[k]@M[:,sl])\n            v[y[k]%2]-=1\n            eta=.01/np.sqrt(1+n/256)\n            M[:,sl]-=eta*(np.outer(X[k],v)+.01*M[:,sl]);n+=1\n        if valid[j]:\n            for sl in (slice(0,2),slice(2,4)):\n                out[j,sl]=.5*probabilities(X[j]@M[:,sl])\n    np.testing.assert_allclose(out.sum(1),1)\n    np.testing.assert_allclose(out[:,2:].sum(1),.5)\n    return out,n\n\n"+"def evaluate(")
    trigger="        S['prior_counts']="
    assert exact.count(trigger)==1
    exact=exact.replace(trigger,"        S['condamp']=amponly(t,h,X,to,W,test,valid)\n"+trigger)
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
            train=train&(t>=stamp(start-1))
            test=test&ao
            assert np.all(t[test]>=test_jan) and np.all(t[train]<test_jan-h)
            assert np.all(t[train]>=stamp(start-1)) and np.all(t<lim)
            assert len(np.intersect1d(t[test],t[train]))==0
            return t,h,y,q,p,test,ok,train,F,amp,ao
        ns['load_all']=one_year
        assert exact.count("('union',2020,2021)")==1
        g={'__name__':'__replay__','TRACE':{},'fusion':fusion}
        exec(exact.replace("('union',2020,2021)",str(('union',start,start+1))),g)
        g['selftest']()
        k=c<lim
        result=g['evaluate'](ns,'H1',c[k],a[k])
        out[str(start)]=dict(coverage=coverage,result=g['TRACE'])
    print(json.dumps(out,indent=2))
if __name__=='__main__':go()
