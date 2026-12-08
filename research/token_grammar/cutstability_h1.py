"""H1-717: compare identical typed phrases under causal cut perturbations."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="90cbcde03679551b3125be31828fc596efbf9cad"
def ratios(x):
    op,hi,lo,cl=x.reshape(-1,4,4,4).transpose(3,0,1,2)
    h,l,o,c=hi.max(2),lo.min(2),op[:,:,0],cl[:,:,-1];d=h-l
    return np.round(np.stack([np.divide(c-o,d,out=np.zeros_like(d),where=d>0),
                   np.divide(h+l-o-c,d,out=np.zeros_like(d),where=d>0)],axis=-1),12)
def pack(s,r):
    a=s*r
    return np.c_[s.mean(1),a.mean(1),s[:,-2:].mean(1),a[:,-2:].mean(1)]
def stability(s):
    return (s[0]==s[1])&(s[1]==s[2])
def fields(x):
    r=np.array([ratios(a) for a in x]);s=np.sign(r)*(abs(r)>.10)
    m=np.concatenate([np.c_[z.mean(1),abs(z).mean(1)] for z in s],axis=1)
    rot=np.stack([np.roll(s[0],2,axis=1),s[1],np.roll(s[2],2,axis=1)])
    continuous=np.clip(1-np.ptp(r,axis=0)/2,0,1)
    return dict(cross=np.c_[m,pack(stability(s),s[1])],rotated=np.c_[m,pack(stability(rot),s[1])],
                continuous=np.c_[m,pack(continuous,s[1])],margins=m)
def windows(t,x,end):
    z=[source(t,x,end-i*tr.H1) for i in range(3)]
    return [v for v,k in z],np.logical_and.reduce([k for v,k in z])
def check():
    s=np.tile(np.array([1.,1.,-1.,-1.])[None,None,:,None],(3,1,1,2))
    assert stability(s).all()
    s[0]=np.roll(s[0],2,axis=1);assert not stability(s).any()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=windows(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=windows(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(fields(f),fields(g))
    np.testing.assert_equal(fields(f),fields([w+np.log(5.) for w in f]))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,ok=windows(ht,hx,end);fs=fields(x)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==m)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
            feature_rows_changed={k:int(np.any(v[adj,12:]!=fs["cross"][adj,12:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

