"""H1-716: enforce observation-quantization controls for typed words."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="2661ca5ad7704f0a6f796d514f6954001894fcf6"
def sign(x):
    return np.sign(x)*(abs(x)>.10)
def fragile(x):
    return np.mean([sign(np.rint(x/h)*h)!=sign(x) for h in (.0625,.125,.25)],axis=0)
def pack(s,r):
    a=s*np.sign(r)
    return np.c_[s.mean(1),a.mean(1),s[:,-4:].mean(1),a[:,-4:].mean(1)]
def fields(x):
    o,h,l,c=x.transpose(2,0,1);amp=h-l
    r=np.round(np.stack([np.divide(c-o,amp,out=np.zeros_like(amp),where=amp>0),
                         np.divide(h+l-o-c,amp,out=np.zeros_like(amp),where=amp>0)],axis=-1),12)
    b,k=word(x).transpose(1,0,2)
    m=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            k.mean(1),abs(k).mean(1),k[:,-4:].mean(1),abs(k[:,-4:]).mean(1)]
    s=fragile(r)
    lag=s.copy();lag[:,:,1]=np.roll(s[:,:,1],3,axis=1)
    proximity=np.maximum(0,1-abs(abs(r)-.10)/.125)
    return dict(cross=np.c_[m,pack(s,r)],phase=np.c_[m,pack(lag,r)],
                proximity=np.c_[m,pack(proximity,r)],margins=m)
def check():
    x=np.array([.08,.11,.23]);np.testing.assert_equal(sign(x),[0,1,1])
    np.testing.assert_equal(fragile(x),[1/3,1/3,0])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(fields(f),fields(g))
    np.testing.assert_equal(fields(f),fields(f+np.log(5.)))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,ok=source(ht,hx,end);fs=fields(x)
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
            feature_rows_changed={k:int(np.any(v[adj,8:]!=fs["cross"][adj,8:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

