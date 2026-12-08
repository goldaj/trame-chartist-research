"""H1-729: carry the cadence between the last two prefix accents."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="66e79f2c83eed0969b12b18b2a960b15bee7322b"
def tempo(x):
    r=np.arange(8);v=np.sort(np.where(x[:,:8],r,-1),axis=1)
    d=np.where(v[:,-2]>=0,v[:,-1]-v[:,-2],0)
    return d,(d[:,None]>0)&((r+8-v[:,-1,None])%np.maximum(d[:,None],1)==0)
def pack(s,b,k):
    n=np.maximum(s.sum(1),1)
    return np.c_[(s*b).sum(1)/n,(s*abs(b)).sum(1)/n,(s*k).sum(1)/n,(s*abs(k)).sum(1)/n]
def fields(x):
    o,h,l,c=x.transpose(2,0,1);amp=h-l
    d,s=tempo((amp>0)&(np.round(abs(c-o),12)>=.6*np.round(amp,12)))
    b,k=word(x).transpose(1,0,2)
    m=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            k.mean(1),abs(k).mean(1),k[:,-4:].mean(1),abs(k[:,-4:]).mean(1),d/7,s.mean(1)]
    b,k=b[:,-8:],k[:,-8:]
    baseline=np.arange(8)>=8-s.sum(1)[:,None]
    return dict(cross=np.c_[m,pack(s,b,k)],rotated=np.c_[m,pack(np.roll(s,1,axis=1),b,k)],
                recent=np.c_[m,pack(baseline,b,k)],margins=m),d
def check():
    x=np.zeros((3,16),bool);x[0,[3,5,7]]=True;x[1,[1,7]]=True;x[2,7]=True
    d,m=tempo(x);np.testing.assert_equal(d,[2,6,0])
    np.testing.assert_equal(np.flatnonzero(m[0]),[1,3,5,7])
    y=x.copy();y[:,8:]=True;np.testing.assert_equal(tempo(x),tempo(y))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(fields(f),fields(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,ok=source(ht,hx,end);fs,period=fields(x)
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
            period_counts=np.bincount(period[adj],minlength=8).tolist(),feature_rows_changed={k:int(np.any(v[adj,10:]!=fs["cross"][adj,10:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

