"""D1-593: trainable tanh widths, frozen witness, paired seeds."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="b2a872dde2d51a9d66a012727ce7e3c58440829a"
def word(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    span=np.round(hi-lo,12)
    w=np.round(hi-np.maximum(op,cl)-np.minimum(op,cl)+lo,12)
    b=np.round(cl-op,12)
    values=[np.divide(v,span,out=np.zeros_like(v),where=span>0) for v in (b,w)]
    return np.concatenate([r.reshape(-1,4,4).mean(2) for r in values],1)
def init(k,seed):
    r=np.random.default_rng(seed)
    w=r.standard_normal((64,8)).T[:,:k]/np.sqrt(8)
    b=.5*r.standard_normal(64)[:k]
    return (w,b,np.zeros(8),np.zeros(k))
def forward(x,state):
    w,b,l,v=state
    h=np.tanh(x@w+b)
    return x@l+h@v/np.sqrt(len(v)),h
def grad(x,y,state,origin):
    w,b,l,v=state;w0,b0,*_=origin
    f,h=forward(x,state);r=f-y;scale=np.sqrt(len(v))
    d=r[:,None]*(1-h*h)*v[None,:]/scale
    loss=.5*np.mean(r*r)+.05*(l@l+v@v)+.005*(np.sum((w-w0)**2)+np.sum((b-b0)**2))
    n=len(x)
    return loss,(x.T@d/n+.01*(w-w0),d.mean(0)+.01*(b-b0),x.T@r/n+.1*l,h.T@r/n/scale+.1*v)
def train_model(x,y,xt,k,seed,freeze=False):
    origin=init(k,seed);s=tuple(w.copy() for w in origin)
    for step in range(1,65):
        _,g=grad(x,y,s,origin)
        s=tuple(w if freeze and j<2 else w-.2*g[j] for j,w in enumerate(s))
        if step==8:short=forward(xt,s)[0]
    return short,forward(xt,s)[0],float(np.linalg.norm(s[0]-origin[0]))
def check():
    x=np.arange(40).reshape(5,8)/40-.5;y=np.arange(5)/5-.4
    o=init(16,20261208);large=init(64,20261208)
    for a,b in [(o[0],large[0][:,:16]),(o[1],large[1][:16])]:np.testing.assert_equal(a,b)
    s=tuple(a+.03 for a in o)
    l,g=grad(x,y,s,o)
    for j in range(len(s)):
        p=list(s);p[j]=s[j].copy();p[j].flat[0]+=1e-6
        m=list(s);m[j]=s[j].copy();m[j].flat[0]-=1e-6
        num=(grad(x,y,p,o)[0]-grad(x,y,m,o)[0])/2e-6
        assert abs(num-g[j].flat[0])<1e-7
    assert train_model(x,y,x,16,20261208)[2]>0 and train_model(x,y,x,16,20261208,True)[2]==0
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(word(f),word(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1);f=word(x)
    names=("smallquick","smalllong","largequick","cross","frozen");seeds=(20261208,20261209)
    per={s:{k:q.copy() for k in names} for s in seeds}
    pred={k:q.copy() for k in ("base","ridge",*names)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    movement={k:[] for k in ("small","large","frozen")}
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==month)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        mu=f[train].mean(0);w=f[train]-mu;v=f[ev]-mu;r=(y-q)[train]
        for s in seeds:
            u,uu,d=train_model(w,r,v,16,s);movement["small"].append(d)
            l,ll,d=train_model(w,r,v,64,s);movement["large"].append(d)
            _,fr,d=train_model(w,r,v,64,s,True);movement["frozen"].append(d)
            for k,raw in zip(names,(u,uu,l,ll,fr)):
                per[s][k][ev]=np.clip(q[ev]+.5*raw,0,1)
        for k in names:pred[k][ev]=np.mean([per[s][k][ev] for s in seeds],axis=0)
        pred["ridge"][ev]=tr.fit(f,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    def ba(v):
        j=v>p
        return float(((j&y.astype(bool)).sum()/y.sum()+((~j)&(~y.astype(bool))).sum()/(len(y)-y.sum()))/2)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      mean_hidden_movement={k:float(np.mean(d)) for k,d in movement.items()},
      ba_by_seed={s:{k:ba(v) for k,v in per[s].items()} for s in seeds},
      changed_vs_frozen=int(((pred["cross"]>p)!=(pred["frozen"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
