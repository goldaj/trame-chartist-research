"""D1-640: condition analogues on an age-matched negative control."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="c5774ba116dd810197101104d3d43acbf53dc2b4"
def neighbours(train,query):
    d=np.count_nonzero(query[:,None,:,:]!=train[None,:,:,:],axis=(2,3))
    # TRAIN is reversed chronologically by caller; stable ordering supplies tie-break.
    i=np.argsort(d,axis=1,kind="stable")[:,:32]
    return i,np.take_along_axis(d,i,axis=1)
def matched(age,chosen,resid,rng):
    group=age//90
    labels,n=np.unique(group[chosen],return_counts=True)
    expected=0.; draw=[]
    for g,c in zip(labels,n):
        ok=np.flatnonzero(group==g)
        expected+=c*resid[ok].mean()
        draw.extend(rng.choice(ok,int(c),replace=False))
    assert np.array_equal(np.sort(group[draw]),np.sort(group[chosen]))
    return expected/len(chosen),np.mean(resid[draw]),sorted(draw)!=sorted(chosen)
def check():
    age=np.array([25,30,200]);p=np.array([.25,.75,.9])
    m,r,d=matched(age,[0,1],p,np.random.default_rng(20261209))
    assert (m,r,d)==(.5,.5,False)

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
    x,ok=source(ht,hx,end);w=word(x);keys=("cross","age_mean","age_draw");near=[];different=0;age_all=[];rng=np.random.default_rng(20261209)
    pred={k:q.copy() for k in ("base",*keys)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        ix=np.flatnonzero(train)[::-1];resid=y[ix].astype(float)-q[ix]
        ni,d=neighbours(w[ix],w[ev]);near.extend(d[:,0].tolist())
        controls=[]
        for t0,chosen in zip(t[ev],ni):
            age=(t0-t[ix])//tr.DAY
            assert np.min(age)>20
            controls.append(matched(age,chosen,resid,rng));age_all.extend(age[chosen])
        a=np.array(controls);different+=int(a[:,2].sum())
        corr=dict(cross=resid[ni].mean(1),age_mean=a[:,0],age_draw=a[:,1])
        for k,r in corr.items():pred[k][ev]=np.clip(q[ev]+.10*r,0,1)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    original=Path("daily639/a/private_predictions.npz")
    with np.load(original,allow_pickle=False) as archive:
        for kn,v in dict(t=t,y=y,prior=p,cross=pred["cross"]).items():np.testing.assert_equal(archive[kn],v)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
            nearest_distance_median=float(np.median(near)),nearest_distance_zero=int(np.sum(np.array(near)==0)),draw_neighbors_changed=different,median_neighbour_age_days=float(np.median(age_all)),previous_archive_sha256=sha256(original.read_bytes()).hexdigest(),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

