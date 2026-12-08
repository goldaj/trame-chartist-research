"""H1-698: immutable typed back-references."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="2f96df2ae16d0587485af49d567426305714b507"
def back(seq,prev=None):
    seen={};out=[]
    for i,x in enumerate(seq):
        k=(prev[i],x) if prev is not None else x
        out.append(i-seen[k] if k in seen else 0)
        seen[k]=i
    return np.array(out)
def reprs(seq):
    seq=np.asarray(seq)
    prev=np.r_[2,seq[:-1]]
    vals=dict(cross=back(seq,prev),untyped=back(seq),scrambled=back(seq,np.roll(prev,3)))
    m=[np.mean(seq),np.mean(seq==0),seq[-1]]
    fs={}
    for k,d in vals.items():
        valid=d>0
        fs[k]=[valid.mean(),d.sum()/max(1,valid.sum())/16,(d@seq)/max(1,valid.sum())/16,d[-1]/16]
    return np.array(m),fs
def fields(x):
    res={k:[] for k in ("cross","untyped","scrambled","margins")}
    for b,w in word(x):
        bm,bf=reprs(b);wm,wf=reprs(w)
        m=np.r_[bm,wm];res["margins"].append(m)
        for k in bf:res[k].append(np.r_[m,bf[k],wf[k]])
    return {k:np.asarray(v) for k,v in res.items()}
def check():
    seq=[1,-1,1,1,-1,1,0,-1]
    z=back(seq,[2]+seq[:-1])
    assert z[2]==0 and back(seq)[2]==2 and z[4]==3
    for i in range(len(seq)+1):np.testing.assert_equal(back(seq[:i],([2]+seq[:-1])[:i]),z[:i])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(fields(f),fields(g))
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
      feature_rows_changed={k:int(np.any(v[adj,6:]!=fs["cross"][adj,6:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
