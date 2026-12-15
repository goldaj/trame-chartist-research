from pathlib import Path
import numpy as np,pandas as pd, hashlib, json,sys
H=3600;M=300;END=1640995200
PINS={2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',
2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
p=Path(sys.argv[2]).read_text()
assert 'def bank(yr):' in p and '\ndef encode' in p
exec(compile('def bank(yr):'+p.split('def bank(yr):',1)[1].split('\ndef encode',1)[0],sys.argv[2],'exec'))
p=Path(sys.argv[3]).read_text()
assert 'def mode(flags):' in p and '\nR={}' in p
CAP=6
exec(compile('def mode(flags):'+p.split('def mode(flags):',1)[1].split('\nR={}',1)[0],sys.argv[3],'exec'))
def utc(y):return int(np.datetime64(f'{y}-01-01','s').astype(int))
Y={}; B=bank(2020)|bank(2021)
for yr in (2020,2021):
    ws=[];missing=neutral=0; raw=0
    for o in range(utc(yr),utc(yr+1),H):
        raw+=1
        tt=o-M*np.arange(12,0,-1)
        assert tt[-1]==o-M and tt[0]==o-H and np.all(np.diff(tt)==M)
        if not all(t in B for t in tt):missing+=1;continue
        r=[B[t] for t in tt]
        if 0 in r:neutral+=1;continue
        signs=[z>0 for z in r]
        ws.append(tuple(a==b for a,b in zip(signs,signs[1:])))
    Y[yr]=(np.array(ws),raw,missing,neutral)
p0=float(Y[2020][0].mean())
R=dict(training_constant_repeat_p=p0,by_year={})
for yr,(X,raw,missing,neutral) in Y.items():
    n=len(X);assert n+missing+neutral==raw and X.shape==(n,11)
    S={};changes=0
    for arm in ('word','grid6','free','P','A','equal','train_constant'):
        if arm in ('equal','train_constant'):
            Q=np.full_like(X,.5 if arm=='equal' else p0,dtype=float); e={}
        else:
            words=[];suffix=[];switches=[]
            for row in X.tolist():
                q,m,z,k=scan(row,arm);words.append((q,m))
                suffix.append(k);switches.append(int(sum(m[1:]!=m[:-1])))
                if arm=='word':
                    assert restore(z,k)==row and all(1<=n0<=6 for n0,_ in z)
                    P2,E,Modes,N=scan(row,'free')
                    assert np.array_equal(P2,q) and np.array_equal(E,m)
                    changes+=int(len(z))
            Q=np.asarray([q for q,_ in words])
            e=dict(unfinished_steps_mean=float(np.mean(suffix)),mode_switches_mean=float(np.mean(switches)))
        lr=np.where(X,Q,1-Q)
        score=np.where(Q==.5,.5,(Q>.5)==X)
        S[arm]=dict(bits=float(-np.log2(lr).mean()),accuracy=float(score.mean()),**e)
    S['word']['closed_words_mean']=changes/n
    R['by_year'][yr]=dict(qualified=n,origins=raw,neutral=neutral,missing=missing,observed_repeat_rate=float(X.mean()),scores=S)
print(json.dumps(R,indent=2))
