"""Noncommutative cancellation of two signed candle letters, H1-381."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.misalign_h1 import windows
from research.token_grammar.wickchoir import read, summary

PROTOCOL = "0cf2d94218d0b6cc8ee86b4642b79ab1c7d5fb65"

def reduce_word(word):
    stack = []
    for z in word:
        if not z:
            continue
        if stack and stack[-1] == -z:
            stack.pop()
        else:
            stack.append(z)
    return stack

def glyph(words):
    def one(word):
        s = reduce_word(word)
        tail = [next((int(np.sign(z)) for z in reversed(s) if abs(z)==j),0) for j in (1,2)]
        return [len(s)/24, sum(int(np.sign(z)) for z in s[-3:])/24, tail[0]/24, tail[1]/24]
    return np.array([one(w) for w in words], dtype=float)

def encode(x):
    p, v = x[:,-25:,3], x[:,-25:,4]
    sign = np.sign(p[:,1:]-p[:,:-1]).astype('int8')
    word = sign * np.where(v[:,1:]>=v[:,:-1],1,2)
    order = np.random.default_rng(20261207).permutation(24)
    return dict(cross=glyph(word),sorted=glyph(np.sort(word,axis=1)),shuffle=glyph(word[:,order]))

def check():
    tr.check()
    q = np.array([[1,2,-1,-2],[1,-1,2,-2]])
    np.testing.assert_array_equal(np.sort(q[0]),np.sort(q[1]))
    np.testing.assert_array_equal(glyph(q)[:,0],[4/24,0])
    t=np.arange(1,51)*tr.H1
    x=np.tile([7.,9.,6.,8.,1.],(50,1))
    x[:,3]+=np.sin(np.arange(50))*.1
    x[:,4]+=np.cos(np.arange(50))*.1
    o=np.array([49*tr.H1])
    a,ok=windows(t,x,o)
    before=encode(a)
    assert ok.all() and not windows(np.delete(t,45),np.delete(x,45,axis=0),o)[1].any()
    x[-1]*=17
    b,_=windows(t,x,o)
    after=encode(b*np.array([3,3,3,3,5]))
    for k in before:
        np.testing.assert_array_equal(before[k],after[k])

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    w,ok=windows(ht,hx,t-tr.H1)
    obs=encode(w)
    m=tr.month(t)
    pred={k:q.copy() for k in ("base",*obs)}
    adjust=np.zeros(len(t),bool)
    for k in np.unique(m):
        now=int(k.astype("datetime64[s]").astype(int))
        train=ok&(t<now-20*tr.H1)
        ev=ok&(m==k)
        if train.sum()<720 or not ev.any(): continue
        adjust|=ev
        for key,z in obs.items(): pred[key][ev]=tr.fit(z,q,y,train,ev)
    assert adjust.any() and all(np.array_equal(z[~adjust],q[~adjust]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adjust.sum()),
                pooled=summary(t,y,p,pred),matched=summary(t[adjust],y[adjust],p[adjust],
                                                          {k:z[adjust] for k,z in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adjust,**pred)
    print(json.dumps(result["pooled"]))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    main(p.parse_args().out)
