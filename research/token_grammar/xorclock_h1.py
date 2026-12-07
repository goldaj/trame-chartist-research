"""Synthetic qualification for joint price/macro channels and release timing."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np

PROTOCOL="babfe903090c6f1cc1aeb17f840f0458aa2393a6"

def build(kind,rng,invert=False):
    sets=[]
    for p,m in ((-1,-1),(-1,1),(1,-1),(1,1)):
        direction=p if kind=="price" else (p*m if kind=="interaction" else 0)
        if invert: direction=-direction
        positive=256+128*direction
        sets.append(np.c_[np.full(512,p),np.full(512,m),np.arange(512)<positive])
    out=np.concatenate(sets,axis=0)
    return out[rng.permutation(len(out))]

def stats(train,ev):
    tp,tm,y=train.T; p,m,target=ev.T
    result={}
    def pred(tp,ep):
        return np.array([y[tp==n].mean() for n in ep])
    v=pred(tp,p); w=pred(tm,m)
    for k,out in dict(price=v,macro=w,late=(v+w)/2,joint=pred(tp*3+tm,p*3+m)).items():
        yes=out>.5; z=target==1
        result[k]=dict(ba=float((yes[z].mean()+ (~yes[~z]).mean())/2),
                       brier=float(np.mean((out-target)**2)))
    return result

def state(releases,at):
    # Tuple: availability, observation identifier, value.
    elig=[(t,d,v) for t,d,v in releases if t<=at]
    if not elig: return None
    t,d,v=elig[-1]
    return (d,v,at-t)

def check():
    tape=[(100,30,.2),(200,30,-.3)]
    assert state(tape,99) is None
    assert state(tape,199)==(30,.2,99) and state(tape,200)==(30,-.3,0)
    extended=[(100,30,.2),(210,30,7),(250,31,-1)]
    assert state(tape,199)==state(extended,199)

def run(out):
    check()
    rng=np.random.default_rng(20261207)
    worlds={}
    for name,kind,flip in (("null","null",False),("price","price",False),
                           ("interaction","interaction",False),("regime_flip","interaction",True)):
        a=build(kind,rng);b=build(kind,rng,flip)
        worlds[name]=stats(a,b)
    for k in ("price","macro","late"):
        assert worlds["interaction"][k]["ba"]==.5
    assert {k:v["joint"]["ba"] for k,v in worlds.items()}==dict(null=.5,price=.75,interaction=.75,regime_flip=.25)
    assert worlds["price"]["price"]["ba"]==.75 and worlds["regime_flip"]["late"]["ba"]==.5
    data=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
              market_data=False,asof_fixture="passed",n_train=2048,n_eval=2048,worlds=worlds)
    out.parent.mkdir(exist_ok=True,parents=True)
    out.write_text(json.dumps(data,indent=2,sort_keys=True)+"\n")
    print(out.read_text())

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    run(p.parse_args().out)
