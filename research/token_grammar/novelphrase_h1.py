"""LZ78 novel phrase parsing on an explicitly anchored window."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary

PROTOCOL="64b8522a574cb6ef5513b162b3b4ddd70e3c8fcd"

def parse(word):
    dictionary={():0};emissions=[];phrases=[];pending=()
    for symbol in word:
        symbol=int(symbol)
        joined=(*pending,symbol)
        if joined in dictionary:
            pending=joined
            continue
        emissions.append((dictionary[pending],symbol))
        phrases.append(joined)
        dictionary[joined]=len(phrases)
        pending=()
    return phrases,pending,emissions

def recover(emissions,pending):
    dictionary=[()];out=()
    for idx,s in emissions:
        phrase=(*dictionary[idx],s)
        dictionary.append(phrase)
        out+=phrase
    return out+pending

def encode(a):
    s=np.maximum(np.median(abs(a[:,:8]),axis=1),1e-14)
    v=a[:,8:]
    return np.sign(v).astype(int)*(1+(abs(v)>s[:,None]))

def state(a,fixed=False):
    out=[]
    for row in a:
        if fixed:
            phrases=[tuple(row[j:j+3]) for j in range(0,len(row)-2,3)];pending=tuple(row[len(phrases)*3:])
        else:
            phrases,pending,_=parse(row)
        sgn=np.sign(sum(phrases[-1]))
        rate=np.mean([np.sign(sum(p))==sgn for p in phrases])
        out.append([len(phrases)/24,len(phrases[-1])/24,sum(phrases[-1])/(2*len(phrases[-1])),rate,len(pending)/24])
    return np.asarray(out)

def check():
    a=[1,1,1,2,-1,-1]; b=[-1,1,2,1,-1,1]
    aa,pend,em=parse(a)
    assert sorted(a)==sorted(b) and aa!=parse(b)[0]
    assert recover(em,pend)==tuple(a)
    assert parse(a+[-2,1])[0][:len(aa)]==aa
    assert parse([1,1])[1]==(1,)
    t=np.arange(80)*tr.H1; v=100*np.exp(np.cumsum(np.resize([.001,-.003,.005],len(t))))
    end=t[[60]]
    a,aa=tr.take(t,v,end,tr.H1,32);v[61:]*=2
    b,bb=tr.take(t,v,end,tr.H1,32)
    assert aa.all() and bb.all();np.testing.assert_array_equal(a,b)

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    a,ok=tr.take(ht,hx[:,3],t-tr.H1,tr.H1,32)
    z=encode(a)
    marg=np.column_stack([(z==k).mean(1) for k in (-2,-1,0,1,2)])
    x=state(z); w=state(z[:,np.r_[np.random.default_rng(20261207).permutation(23),23]]);f=state(z,True)
    obs=dict(cross=np.c_[marg,x],permuted=np.c_[marg,w],inventory=marg,fixed=np.c_[marg,f])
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
                mean_phrase_counts=[float(a[adj,0].mean()*24) for a in (x,w,f)],
                mean_last_phrase_lengths=[float(a[adj,1].mean()*24) for a in (x,w,f)],
                mean_open_length=float(x[adj,-1].mean()*24),open_origins=int((adj&(x[:,-1]>0)).sum()),
                pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
