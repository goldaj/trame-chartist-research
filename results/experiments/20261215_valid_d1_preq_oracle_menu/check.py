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
    exact=exact.replace(trigger,"        TRACE[name]={'t':t[test],'y':y[test],'cut':q[test]>p[test],**{m:S[m][0][test,2:].sum(1)>.5 for m in ('frozen','decaying','bias','transition','shape')}}\n"+trigger)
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
        g={'__name__':'__replay__','TRACE':{}}
        exec(exact.replace("('union',2020,2021)",str(('union',start,start+1))),g)
        g['selftest']()
        k=c<lim
        result=g['evaluate'](ns,'D1',c[k],a[k])
        assert all(w['eval']['union']['n']==w['eval']['union']['valid'] for w in result.values())
        game=g['TRACE']
        bank={f'{name}:{m}':p for name,z in game.items() for m,p in z.items() if m not in ('t','y','cut')}
        first=game['intervals']; y=first['y'];ref=first['cut']==y
        assert np.array_equal(y,game['signed_volume']['y']) and np.array_equal(first['cut'],game['signed_volume']['cut'])
        unique={}
        for name,v in bank.items():unique.setdefault(v.tobytes(),name)
        unseen=list(unique.values())
        assert all(np.any(v) and not np.all(v) for v in bank.values())
        opposite_pairs=sum(np.all(bank[i]!=bank[k]) for ii,i in enumerate(unseen) for k in unseen[ii+1:])
        assert opposite_pairs==0
        mass=np.where(y,50/y.sum(),50/(~y).sum())
        def score(ids):
            return float(mass@np.logical_or.reduce([ref]+[bank[k]==y for k in ids]))
        from itertools import combinations
        cand=sorted(combinations(unseen,2))
        best=max(cand,key=score)
        if start==2018:fixed=best
        frozen=tuple(f'{name}:frozen' for name in game)
        family={m:tuple(f'{a}:{m}' for a in game) for m in ('shape','transition','bias','decaying')}
        S={k:score(frozen+ids) for k,ids in family.items()}
        out[str(start)]=dict(
            n=len(y),n_distinct=len(unseen),opposite_pairs=int(opposite_pairs),positive_fraction={key:float(v.mean()) for key,v in bank.items()},twin=score(()),twin_frozen=score(frozen),
            with_frozen_family=S,all=score(unseen),best_pair=best,best_pair_oracle=score(best),
            same_2018_pair=fixed,same_2018_pair_oracle=score(fixed),complete_pair=score(family['decaying']),
            unique_repairs={name:int(sum((bank[name]==y)&~np.logical_or.reduce([ref]+[bank[k]==y for k in unseen if k!=name]))) for name in unseen},
            all_model_disagreements={name:int(sum(bank[name]!=first['cut'])) for name in unseen},
            autonomous={name:float(mass@(bank[name]==y)) for name in unseen})

        # Keep the whole vote row intact: rotate it among identical month/reference-side opportunities.
        month=first['t'].astype('datetime64[s]').astype('datetime64[M]')
        votes=np.stack([bank[k] for k in unseen],axis=1)
        rnd=np.random.default_rng(20261215)
        witness=np.zeros(512)
        for mm in np.unique(month):
            for side in (False,True):
                ii=np.flatnonzero((month==mm)&(first['cut']==side))
                if not len(ii):continue
                flips=(votes[ii]!=side).any(axis=1)
                score_w=(mass*(~ref))[ii]
                rot=rnd.integers(1,len(ii),size=512) if len(ii)>1 else np.zeros(512,dtype=int)
                for k,r in enumerate(rot):
                    x=np.roll(flips,r);assert x.sum()==flips.sum()
                    witness[k]+=x@score_w
        good=[name for name in unseen if .1<=bank[name].mean()<=.9]
        out[str(start)]['skew_controls']=dict(
            twin_plus_constant_bull=float(mass@(ref|y)),rotated_total=np.quantile(witness+score(()),[.025,.5,.975]).tolist(),
            witness_ge=int(sum(witness+score(())>=score(unseen)-1e-12)),
            moderate_branches=len(good),oracle_moderate=score(good),twin_positive_fraction=float(first['cut'].mean()))
    print(json.dumps(out,indent=2))
if __name__=='__main__':go()
