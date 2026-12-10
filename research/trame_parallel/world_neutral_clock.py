"""TRAIN-only gold neutral calibration, preserving status and all other blocks."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.trame_parallel.world_failure_budget import PINS,NAMES
from research.trame_parallel.world_joint_decision import best
from research.trame_parallel.world_announcement_oracle import WRAP
NEUT=(np.arange(27)%3==1)

def tilt(p,l):
    h=p*np.exp(l[:,None]*NEUT)
    return h/h.sum(axis=1,keepdims=True)

def alpha(p,y):
    # Jeffreys half count, finite even when TRAIN does not contain a neutral.
    goal=(y.sum()+.5)/(len(y)+1)
    lo,hi=-12.,12.
    for _ in range(40):
        mid=(lo+hi)/2
        if tilt(p,np.full(len(y),mid))[:,NEUT].sum(1).mean()<goal:lo=mid
        else:hi=mid
    return (lo+hi)/2

def run(paths):
    out={}
    for (hz,n,_,digest),p in zip(PINS,paths,strict=True):
        assert sha256(p.read_bytes()).hexdigest()==digest
        with np.load(p,allow_pickle=False) as d:
            t=d['t'].astype('datetime64[s]')
            assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64('2022-01-01')
            f=[];z=[]
            for k in NAMES:
                s,w,m,v=[d[k+'_'+j] for j in ('mask','payload','conditional_mask','conditional_word')]
                f.append(np.c_[m[:,[0,1,3]],m[:,2,None]*v])
                z.append(WRAP(s,w))
        assert NAMES[2]=='PAXGUSDT'
        sec=np.timedelta64(3600 if hz=='H1' else 86400,'s')
        split=np.datetime64('2021-07-01')
        te=t>=split;ta=t+sec<split
        day=(t+sec).astype('datetime64[D]').astype(int)
        phase=(day+3)%7>=5
        a=f[2];s=a[:,3:].sum(1);g=a[:,3:]/s[:,None];y=z[2]
        new=y>=3;neut=new&((y-3)%3==1)
        tr=ta&new
        ga=alpha(g[tr],neut[tr])
        def off(ph):
            m=tr&ph
            return alpha(g[m],neut[m]) if m.sum()>=30 else ga
        controls={"base":np.zeros(n),"global":np.full(n,ga),
                  "utc_weekend":np.where(phase,off(phase),off(~phase))}
        dist=te&new
        yworld=np.zeros(n,np.int64)
        for a1 in z:yworld=yworld*30+a1
        scores={}
        for tag,l in controls.items():
            w=np.c_[a[:,:3],s[:,None]*tilt(g,l)]
            np.testing.assert_allclose(w[:,3:].sum(1),s,atol=1e-12)
            blocks=[(w if i==2 else q)[te] for i,q in enumerate(f)]
            top=np.concatenate([best([o[i:i+128] for o in blocks],20)[1] for i in range(0,te.sum(),128)])
            mass=w[:,3:][:,NEUT].sum(1)
            scores[tag]=dict(alpha_weekday=float(l[~phase][0]),alpha_weekend=float(l[phase][0]),
                 neutral_expected=float(mass[te].sum()),neutral_brier=float(np.square(mass[te]-neut[te]).mean()),
                 payload_bits=float(-np.log2(tilt(g,l)[dist,y[dist]-3]).mean()),
                 gold_top1=int((w[te].argmax(1)==y[te]).sum()),
                 world_top20=int((top==yworld[te,None]).any(1).sum()))
        out[hz]=dict(test=int(te.sum()),gold_new_train=int(tr.sum()),gold_neutral_train=int((tr&neut).sum()),
            weekend_train=int((tr&phase).sum()),weekend_neutral_train=int((tr&phase&neut).sum()),
            neutral_test=int((te&neut).sum()),arms=scores,source=digest)
    return out

if __name__=="__main__":print(json.dumps(run(list(map(Path,sys.argv[1:]))),indent=2,sort_keys=True))
