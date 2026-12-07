"""One causal parent/child grammar from a slow trigger to fast fragments."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary
from research.token_grammar.factortoken_h1 import bits

PROTOCOL="0ac744c8a33e7cd808cdd39970be61edcf5a6e4a"

def parent(a):
    sign=a[:,:3].sum(1)*a[:,3]<0
    return sign,np.c_[a/np.maximum(np.abs(a).sum(1,keepdims=True),1e-14),sign]

def child(a,fixed=False):
    n=len(a)
    start=np.zeros(n,int)
    valid=np.ones(n,bool)
    last=np.zeros((n,3))
    prior=np.zeros_like(last)
    cumulative=np.c_[np.zeros(n),np.cumsum(a,axis=1)]
    absolute=np.c_[np.zeros(n),np.cumsum(abs(a),axis=1)]
    ids=np.arange(n)
    for _ in range(9):
        j=start[:,None]+np.arange(6,13)
        jj=np.clip(j,2,58)
        match=(a[ids[:,None],jj-1]*a[ids[:,None],jj-2]<0)&(j<=58)
        length=np.full(n,9) if fixed else np.where(match.any(1),6+match.argmax(1),12)
        end=start+length
        full=valid&(end<=58)
        if not full.any(): break
        f=np.flatnonzero(full)
        e=end[f]
        s=start[f]
        net=cumulative[f,e]-cumulative[f,s]
        eff=net/np.maximum(absolute[f,e]-absolute[f,s],1e-14)
        k=s[:,None]+np.arange(13)
        w=cumulative[f[:,None],np.minimum(k,58)]
        hi=np.where(k<=e[:,None],w,-np.inf).max(1)
        lo=np.where(k<=e[:,None],w,np.inf).min(1)
        level=(cumulative[f,e]-lo)/np.maximum(hi-lo,1e-14)
        prior[f]=last[f]
        last[f]=np.c_[length[f]/12,eff,level]
        start[f]=end[f]
        valid=full
    return np.c_[prior,last,(58-start)/12]

def check():
    t=np.arange(80)*60
    v=100*np.exp(np.cumsum(np.resize([.001,-.003,.005],len(t))))
    origin=t[[62]]
    begin=origin-tr.H1
    a,ok=tr.take(t,v,origin-120,60,58)
    assert ok.all() and origin[0]-120-58*60==begin[0]
    v[61:]*=2
    b,k=tr.take(t,v,origin-120,60,58)
    assert k.all()
    np.testing.assert_array_equal(a,b)
    np.testing.assert_array_equal(child(a),child(b))
    q=np.tile([.1,-.1],(1,29))
    assert child(q)[0,3]==.5 and child(q,True)[0,3]==.75
    assert parent(np.array([[.01,.01,.01,-.01]]))[0][0]

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    pins=tr.validate_minute_sources(folder,Path("input-manifest.json"))
    dt,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    mt,mx=read("M1",folder,60)
    o=t-tr.H1
    a,aa=tr.take(ht,hx[:,3],o-tr.H1,tr.H1,4)
    b,bb=tr.take(ht,hx[:,3],o-tr.H1-7*tr.DAY,tr.H1,4)
    f,ff=tr.take(mt,mx[:,3],o-120,60,58)
    ok=aa&bb&ff
    on,pa=parent(a);old,_=parent(b)
    x=child(f); k=child(f,True)
    obs=dict(cross=np.c_[pa,x*on[:,None]],parent=pa,always=np.c_[pa,x],stale=np.c_[pa,x*old[:,None]],
             fixed=np.c_[pa,k*on[:,None]])
    pred={key:q.copy() for key in ("base",*obs)}
    adj=np.zeros(len(t),bool)
    mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1); ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for key,z in obs.items(): pred[key][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    correct=(q>p)==y
    repair={key:[int((~correct&((v>p)==y)).sum()),int((correct&((v>p)!=y)).sum())] for key,v in pred.items()}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,m1_sha256=pins,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                real_activations=int((on&adj).sum()),stale_activations=int((old&adj).sum()),
                mean_last_child_duration_minutes=float(12*x[adj&on,3].mean()),
                mean_child_open_age_minutes=float(12*x[adj&on,-1].mean()),
                repairs_damages=repair,logscore_bits={key:bits(y,v) for key,v in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    main(Path(sys.argv[1]))
