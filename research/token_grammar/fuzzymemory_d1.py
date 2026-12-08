"""D1-639: nearest typed words and delayed residual memory."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="a64d33b47e288fc356701d8811c4863d32cfc864"
def neighbours(train,query):
    d=np.count_nonzero(query[:,None,:,:]!=train[None,:,:,:],axis=(2,3))
    # TRAIN is reversed chronologically by caller; stable ordering supplies tie-break.
    i=np.argsort(d,axis=1,kind="stable")[:,:32]
    return i,np.take_along_axis(d,i,axis=1)
def check():
    a=np.array([[[1,1,-1,-1],[0,0,1,1]],[[1,-1,1,-1],[0,1,0,1]]])
    i,d=neighbours(a,a[:1]);assert i[0,0]==0 and d[0,1]>0
    z=np.sort(a,axis=2);assert not neighbours(z,z[:1])[1].any()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(word(f),word(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    x,ok=source(ht,hx,end);w=word(x);sorted_word=np.sort(w,axis=2);keys=("cross","bag","reversed","recent");near=[];different=0
    pred={k:q.copy() for k in ("base",*keys)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        ix=np.flatnonzero(train)[::-1];resid=y[ix].astype(float)-q[ix]
        ni,d=neighbours(w[ix],w[ev]);near.extend(d[:,0].tolist())
        bag,_=neighbours(sorted_word[ix],sorted_word[ev]);rev,_=neighbours(w[ix],w[ev,:,::-1])
        different+=int(np.any(ni!=bag,axis=1).sum())
        corr=dict(cross=resid[ni].mean(1),bag=resid[bag].mean(1),reversed=resid[rev].mean(1),recent=resid[:32].mean())
        for k,r in corr.items():pred[k][ev]=np.clip(q[ev]+.10*r,0,1)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
            nearest_distance_median=float(np.median(near)),nearest_distance_zero=int(np.sum(np.array(near)==0)),neighbors_changed_vs_bag=different,
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

