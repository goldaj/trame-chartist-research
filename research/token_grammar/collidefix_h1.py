"""Refine a coarse symbol only when past residual contrasts agree."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary
from research.token_grammar.factortoken_h1 import bits

PROTOCOL="e225feafd23ebd45e8c89a05c866b153a388563d"
N=81

def alphabet(a):
    s=np.sign(np.round(a.reshape(-1,4,3).sum(2),12)).astype(int)+1
    key=s@np.array([27,9,3,1])
    path=np.c_[np.zeros(len(a)),np.round(np.cumsum(a,axis=1),12)]
    bit=(path.argmax(1)<path.argmin(1)).astype(int)
    return key,bit

def stats(ix,r,n):
    c=np.bincount(ix,minlength=n)
    s=np.bincount(ix,weights=r,minlength=n)
    return s,c

def gate(k,r,t,train):
    v=np.flatnonzero(train)
    cut=t[v[len(v)*2//3]]
    groups=(train&(t<cut-20*tr.H1),train&(t>=cut))
    delta=[]; sup=[]
    for group in groups:
        s,c=stats(k[group],r[group],2*N)
        s=(s/np.maximum(c,1)).reshape(N,2)
        delta.append(s[:,1]-s[:,0]); sup.append(c.reshape(N,2).min(1))
    return (np.minimum(*sup)>=20)&(abs(delta[0])>.02)&(abs(delta[1])>.02)&(delta[0]*delta[1]>0)

def fit(keys,r,q,train,ev):
    s,c=stats(keys[train],r[train],3*N)
    z=(s/(c+60))[keys[ev]]
    return np.clip(q[ev]+.5*z,0,1)

def check():
    a=np.zeros((2,12));a[0,:3]=[2,-4,2];a[1,:3]=[-2,4,-2]
    base,extra=alphabet(a)
    assert base[0]==base[1] and extra[0]!=extra[1]
    np.testing.assert_array_equal(alphabet(a),alphabet(2*a))
    t=np.arange(360)*tr.H1
    k=np.arange(360)%2
    train=np.ones(len(t),bool)
    z=.05*(2*k-1)
    assert gate(k,z,t,train)[0]
    z[-120:]*=-1
    assert not gate(k,z,t,train)[0]
    tr.check()

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    o=t-tr.H1
    a,ok=tr.take(ht,hx[:,3],o,tr.H1,12)
    z,lk=tr.take(ht,hx[:,3],o-7*tr.DAY,tr.H1,12)
    ok&=lk
    key,b=alphabet(a); _,old=alphabet(z)
    current=2*key+b;stale=2*key+old
    residual=y-q
    pred={k:q.copy() for k in ("base","merged","all_split","cross","stale")}
    adj=np.zeros(len(t),bool)
    triggered=np.zeros(len(t),bool)
    mo=tr.month(t); states=[]
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1); ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        select=gate(current,residual,t,train)
        select_old=gate(stale,residual,t,train)
        triggered[ev]=select[key[ev]]
        states.append([int(select.sum()),int(select_old.sum())])
        modes=dict(merged=key,all_split=current,cross=np.where(select[key],current,N*2+key),
                   stale=np.where(select_old[key],stale,N*2+key))
        for mode,ids in modes.items(): pred[mode][ev]=fit(ids,residual,q,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    correct=(q>p)==y
    repair={key:[int((~correct&((v>p)==y)).sum()),int((correct&((v>p)!=y)).sum())] for key,v in pred.items()}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                triggered=int(triggered.sum()),states_per_fold=states,repair=repair,
                logscore_bits={key:bits(y,v) for key,v in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,triggered=triggered,**pred)
if __name__=="__main__":
    import sys
    main(Path(sys.argv[1]))
