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
    exact=exact.replace("def evaluate(","def controls(t,h,X,y,W,test,valid,train):\n    ix=np.flatnonzero(test)\n    prior=(np.bincount(y[train],minlength=4)+1)/(train.sum()+4)\n    freq=prior.copy()\n    vel=W[0].copy()\n    output={m:np.full((len(t),4),.25) for m in ('ema_only','ema_full','ema_amplitude','bias_only')}\n    def renorm(x):return x/x.sum()\n    ptr=n=0\n    for i,j in enumerate(ix):\n        while ptr<i and t[ix[ptr]]<=t[j]-h:\n            k=ix[ptr];ptr+=1\n            if not valid[k]:continue\n            f=np.eye(4)[y[k]]\n            freq+=(f-freq)/256\n            p=probabilities(X[k,1:]@W[1:]+vel)\n            vel-=.01/np.sqrt(1+n/256)*(p-f+.01*vel)\n            n+=1\n        if not valid[j]:continue\n        p=probabilities(X[j]@W)\n        output['ema_only'][j]=freq\n        output['ema_full'][j]=renorm(p*freq/prior)\n        r=(freq[:2]+freq[2:])/(prior[:2]+prior[2:])\n        output['ema_amplitude'][j]=renorm(p*np.tile(r,2))\n        output['bias_only'][j]=probabilities(X[j,1:]@W[1:]+vel)\n    for p in output.values():np.testing.assert_allclose(p.sum(1),1)\n    return {m:(v,n) for m,v in output.items()}\n\n"+"def evaluate(")
    trigger="        S['prior_counts']="
    assert exact.count(trigger)==1
    exact=exact.replace(trigger,"        S.update(controls(t,h,X,to,W,test,valid,train))\n"+trigger)
    trigger="            out[str(label)]=dict("
    assert exact.count(trigger)==1
    extra="            full=S['decaying'][0][m].argmax(1)==x\n            ema=S['ema_full'][0][m].argmax(1)==x\n            d=full.astype(int)-ema\n            O['full_vs_ema_full']={'delta_points':100*float(d.mean()),'delta_points_ci':boot(100*d)}\n"
    exact=exact.replace(trigger,extra+trigger)
    trigger="        R[name]="
    assert exact.count(trigger)==1
    exact=exact.replace(trigger,"        TRACE[name]={'t':t[test],'y':y[test],'cut':q[test]>p[test],**{m:S[m][0][test,2:].sum(1)>.5 for m in ('frozen','decaying','bias_only')}}\n"+trigger)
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
        g={'__name__':'__replay__','TRACE':{}}
        exec(exact.replace("('union',2020,2021)",str(('union',start,start+1))),g)
        g['selftest']()
        k=c<lim
        result=g['evaluate'](ns,'H1',c[k],a[k])
        out[str(start)]=dict(coverage=coverage,result=result)
        d=g['TRACE']['motion']; rec=g['TRACE']['recurrence']
        assert np.array_equal(d['t'],rec['t']) and np.array_equal(d['y'],rec['y'])
        Y=d['y']; T=d['t']; C=d['cut']; F=d['frozen']
        A=d['decaying']; B=d['bias_only']; Q=rec['decaying']
        hp=lambda x:x==Y
        same=C==F
        ref=hp(C)|hp(F)
        source={'bias_only':B,'motion_full':A,'recurrence_full':Q}
        support={k:int(sum(C!=v)) for k,v in source.items()}
        mc=T.astype('datetime64[s]').astype('datetime64[M]')
        weights=np.where(Y,50/Y.sum(),50/(~Y).sum())
        W=np.zeros(512); rng=np.random.default_rng(20261215)
        for mm in np.unique(mc):
            for side in (False,True):
                ii=np.flatnonzero((mc==mm)&(C==side)&same)
                if len(ii)<2:
                    if len(ii)==1: W+=(A[ii]!=C[ii])@(weights[ii]*(~ref[ii]))
                    continue
                flips=(A[ii]!=C[ii]); score=weights[ii]*(~ref[ii])
                if not flips.any():continue
                for jj,dlt in enumerate(rng.integers(1,len(ii),size=len(W))):
                    z=np.roll(flips,dlt)
                    assert z.sum()==flips.sum()
                    W[jj]+=z@score
        # Independently recompute oracle gain through paired decisions.
        g0=float(weights@((~ref)&hp(A)))
        assert np.ptp(W)>0 and abs(g0-(weights@(ref|hp(A))-weights@ref))<1e-10
        out[str(start)]['direction_menu']=dict(
            cut=float(weights@hp(C)),cut_frozen=float(weights@ref),added_full=g0,
            oracle={k:float(weights@(ref|hp(v))) for k,v in source.items()},
            cut_frozen_bias_full=float(weights@(ref|hp(B)|hp(A))),
            all=float(weights@(ref|hp(B)|hp(A)|hp(Q))),
            full_unique_vs_bias=int(sum(~(ref|hp(B))&hp(A))),
            unique_against_all={k:int(sum(hp(v)&~np.logical_or.reduce([ref]+[hp(w) for i,w in source.items() if i!=k]))) for k,v in source.items()},
            changes_and_pairs=dict(vs_cut=support,bias_vs_full=int(sum(B!=A)),distinct=len({p.tobytes() for p in (C,F,A,B,Q)})),
            witness=list(np.quantile(W,[.025,.5,.975])),witness_ge=int(sum(W>=g0-1e-12)))

    print(json.dumps(out,indent=2))
if __name__=='__main__':go()
