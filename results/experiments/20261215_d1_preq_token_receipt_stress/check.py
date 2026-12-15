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

def go():
    base=load(sys.argv[1],'10c6180e85ec6d893f128f902da9568d4825835b')
    exact=load(sys.argv[2],'db398c6201313831583e1eb98004c5a69d975803')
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
            a1,v1=ns['exact'](t,t-h)
            a2,v2=ns['exact'](t,t-2*h)
            valid_common=ao&ok&v1&v2&ao[a1]&ao[a2]
            coverage.update(total=int(test.sum()),scored=int((test&valid_common).sum()))
            train=train&(t>=stamp(2017))
            test=test&valid_common
            assert np.all(t[test]>=test_jan) and np.all(t[train]<test_jan-h)
            assert np.all(t[train]>=stamp(2017)) and np.all(t<lim)
            assert len(np.intersect1d(t[test],t[train]))==0
            return t,h,y,q,p,test,ok,train,F,amp,ao
        ns['load_all']=one_year
        assert exact.count("('union',2020,2021)")==1
        modes={'nominal':(0,0),'weights':(1,0),'both':(1,1)}
        results={}
        for scenario,(wg,cg) in modes.items():
            src=exact.replace("('union',2020,2021)",str(('union',start,start+1)))
            for old,new in (
             ('t[sel[ptr]]<=t[j]-h','t[sel[ptr]]<=t[j]-h-min(h,3600)*WEIGHT_GUARD'),
             ("ns['exact'](t,t-h)","ns['exact'](t,t-h*(1+CONTEXT_GUARD))"),
             ('t[valid]-h)','t[valid]-h*(1+CONTEXT_GUARD))'),
             ('grouped_direction_ba=float','sign_logloss=float(-np.log(np.where(yy,z[:,2:].sum(1),z[:,:2].sum(1))).mean()),grouped_direction_ba=float')):
                assert src.count(old)==1,old
                src=src.replace(old,new)
            g={'__name__':'__replay__','WEIGHT_GUARD':wg,'CONTEXT_GUARD':cg}
            exec(src,g)
            if scenario=='nominal':g['selftest']()
            tt=np.arange(21); lab=tt%4; alt=lab.copy();alt[12]=(alt[12]+1)%4
            use=tt>=5; v=np.ones(len(tt),bool); v[:2]=False
            W=np.eye(4)*.1
            X=lambda y:np.eye(4)[y[np.maximum(tt-1-cg,0)]]
            p,_=g['online'](tt,1,X(lab),lab,W,use,v,'decaying')
            ap,_=g['online'](tt,1,X(alt),alt,W,use,v,'decaying')
            first=int(np.flatnonzero(np.any(p!=ap,axis=1))[0])
            assert first==13+cg
            if scenario!='nominal':
                w,_=g['online'](tt,1,X(lab),alt,W,use,v,'decaying')
                assert int(np.flatnonzero(np.any(p!=w,axis=1))[0])>=14
            k=c<lim
            result=g['evaluate'](ns,'D1',c[k],a[k])
            for w in result.values():
                for x in w['eval'].values():
                    assert x['valid']==x['n']
                    for z in x['scores'].values():
                        z['amplitude_logloss_conditional']=z['logloss']-z['sign_logloss']
            results[scenario]=dict(result=result,synthetic_first_changed_target=first)
        out[str(start)]=dict(coverage=coverage,scenarios=results)
    print(json.dumps(out,indent=2))
if __name__=='__main__':go()
