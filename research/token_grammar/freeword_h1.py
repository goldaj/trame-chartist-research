"""Noncommuting cancellation of signed return bins; no recoding of past inputs."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary

PROTOCOL="3110c80df54a99148f6ed187df75e6f874c0b490"

def reduce_word(word):
    stack=[]
    for a in word:
        if not a:
            continue
        if stack and stack[-1]==-a:
            stack.pop()
        else:
            stack.append(a)
    return stack

def encode(a):
    s=np.maximum(np.median(abs(a[:,:8]),axis=1),1e-14)
    v=a[:,8:]
    return np.sign(v).astype(int)*(1+(abs(v)>s[:,None]))

def state(a):
    out=[]
    for row in a:
        word=reduce_word(row)
        seq=word[-4:][::-1]+[0]*max(0,4-len(word))
        out.append([len(word)/16,sum(word)/32,*[v/2 for v in seq]])
    return np.asarray(out)

def check():
    a=[1,2,-1,-2]; b=[1,-1,2,-2]
    assert sorted(a)==sorted(b) and reduce_word(a)==a and reduce_word(b)==[]
    assert reduce_word([1,2,-2,-1])==[]
    assert reduce_word(a+[0])==a
    t=np.arange(80)*tr.H1; v=100*np.exp(np.cumsum(np.resize([.001,-.003,.005],len(t))))
    end=t[[60]]
    a,aa=tr.take(t,v,end,tr.H1,24)
    v[61:]*=2
    b,bb=tr.take(t,v,end,tr.H1,24)
    assert aa.all() and bb.all()
    np.testing.assert_array_equal(a,b)
    np.testing.assert_array_equal(encode(a),encode(a*3))

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    a,ok=tr.take(ht,hx[:,3],t-tr.H1,tr.H1,24)
    z=encode(a)
    marg=np.column_stack([(z==k).mean(1) for k in (-2,-1,1,2)])
    x=state(z); w=state(z[:,np.random.default_rng(20261207).permutation(16)])
    obs=dict(cross=np.c_[marg,x],permuted=np.c_[marg,w],inventory=marg)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1); ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for k,s in obs.items(): pred[k][ev]=tr.fit(s,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                mean_nonzero_symbols=float(np.count_nonzero(z[adj])/adj.sum()),mean_word_length=float(x[adj,0].mean()*16),
                mean_permuted_length=float(w[adj,0].mean()*16),empty_words=int((x[adj,0]==0).sum()),
                empty_permuted=int((w[adj,0]==0).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
