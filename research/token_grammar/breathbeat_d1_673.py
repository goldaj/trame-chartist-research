"""D1-673: causal rhythmic deletion alignment between adjacent phrases."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.rotationshelter_d1 import gather
from research.token_grammar.wickchoir import read,summary
PROTOCOL="4aa45d0ea3be30390f93a80c51a190a8eefbeeaa"
def align(a,b,same=False):
    idx=np.array([np.delete(np.arange(8),j) for j in range(8)])
    first=np.repeat(np.arange(8),8) if not same else np.arange(8)
    second=np.tile(np.arange(8),8) if not same else first
    dif=a[:,idx[first]]-b[:,idx[second]]
    mismatch=np.count_nonzero(dif,axis=2)
    j=mismatch.argmin(1);i=np.arange(len(a))
    return np.c_[mismatch[i,j]/7,(second[j]-first[j])/7,dif[i,j,:].mean(1)]
def fields(x):
    a,b=np.hsplit(np.sign(np.round(np.diff(np.log(x),axis=1),12)),2)
    g=np.c_[a.mean(1),abs(a).mean(1),b.mean(1),abs(b).mean(1)]
    return dict(cross=np.c_[g,align(a,b)],back=np.c_[g,align(a,b[:,::-1])],fixed=np.c_[g,align(a,b,True)],fields=g)
def check():
    a=np.array([[1,0,-1,1,-1,0,1,-1]]);b=np.array([[0,-1,1,-1,0,1,-1,1]])
    assert align(a,b)[0,0]==0 and align(a,b,True)[0,0]>0
    x=np.exp(np.c_[np.zeros(1),np.cumsum(np.c_[a,b]/100,axis=1)])
    for k in fields(x):np.testing.assert_equal(fields(x)[k],fields(x*8)[k])
    t=np.arange(80)*tr.H1;x=np.arange(80)+10;o=t[[55]]-2*tr.H1
    f,a=gather(t,x,o,17);x[54:]*=10;g,b=gather(t,x,o,17)
    assert a.all() and b.all();np.testing.assert_equal(f,g)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    x,ok=gather(ht,hx[:,3],end,17);fs=fields(x)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      mismatch_rate={k:float(v[adj,4].mean()) for k,v in fs.items() if k!="fields"},
      better_than_same=float(np.mean(fs["cross"][adj,4]<fs["fixed"][adj,4])),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


