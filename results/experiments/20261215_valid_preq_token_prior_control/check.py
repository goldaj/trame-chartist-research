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
        g={'__name__':'__replay__'}
        exec(exact.replace("('union',2020,2021)",str(('union',start,start+1))),g)
        g['selftest']()
        k=c<lim
        result=g['evaluate'](ns,'H1',c[k],a[k])
        out[str(start)]=dict(coverage=coverage,result=result)
    print(json.dumps(out,indent=2))
if __name__=='__main__':go()
