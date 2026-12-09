"""H1-773: typed joint segmentation and boundary controls."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word

PROTOCOL="2ee3732300bbd6f062bb072720ef5ac6130c91c8"
K=np.array([8,7,9,6,10,5,11,4,12])
def seam(w,body_only=False):
    a=w[:,:1] if body_only else w
    a=a.astype(np.int64); total=a.sum(2)
    score=np.stack([(221760//(k*(16-k)))*np.square(16*a[:,:,:k].sum(2)-k*total).sum(1) for k in K],1)
    return K[score.argmax(1)]
def pooled(w,k):
    cut=np.arange(16)[None,None,:]<k[:,None,None]
    def fields(a):
        left=(a*cut).sum(2)/k[:,None]
        right=(a*~cut).sum(2)/(16-k[:,None])
        return np.c_[left,right]
    return np.c_[fields(w),fields(abs(w))]
def arms(w):
    k=seam(w)
    base=pooled(w,np.full(len(w),8))
    # Exact duplication of fixed statistics would alter the effective ridge penalty.
    return dict(cross=np.c_[base,pooled(w,k)],reflected=np.c_[base,pooled(w,16-k)],
        body=np.c_[base,pooled(w,seam(w,True))],fields=base,
        length=np.c_[base,k/16])
def check():
    w=np.zeros((1,2,16),dtype=int);w[0,1,:4]=1;w[0,1,4:]=-1
    assert seam(w)[0]==4 and seam(w,True)[0]==8
    a=arms(w);assert not np.array_equal(a['cross'],a['reflected'])
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(100,1))
    o=t[[60]]-2*tr.H1;f,g=source(t,x,o);x[59:,:4]*=10;ff,gg=source(t,x,o)
    assert g.all() and gg.all()
    for k,v in arms(word(f)).items():np.testing.assert_equal(v,arms(word(ff))[k])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1)
    choices=arms(word(x).astype(int))
    pred={k:q.copy() for k in ("base",*choices)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        hist=np.flatnonzero(ok&(t<start-20*tr.H1))[-1440:];ev=ok&(mo==m)
        if len(hist)<720 or not ev.any():continue
        train=np.zeros(len(t),bool);train[hist]=True;adj|=ev
        assert t[train].max()<t[ev].min()
        for k,v in choices.items():pred[k][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      k_histogram=np.bincount(seam(word(x).astype(int))[adj],minlength=17).tolist(), relative_change={k:float(np.mean(np.any(v[adj,8:]!=choices["cross"][adj,8:],axis=1))) for k,v in choices.items() if k in ("reflected","body")},
      changed_vs_cross={k:int(np.sum((w>p)!=(pred["cross"]>p))) for k,w in pred.items()}, repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


