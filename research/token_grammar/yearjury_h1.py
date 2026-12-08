"""H1-528: aggregate chronological year-specific corrections."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="1186b00eacf90e41a52e24a79b345486842cb233"
def semantic(a):
    s=np.sign(np.round(a[:,:,3]-a[:,:,0],12))
    return s.reshape(-1,4,4).mean(2)
def combine(v,n):
    return dict(cross=np.median(v,axis=0),mean=v.mean(0),weighted=np.average(v,axis=0,weights=n),latest=v[-1])
def check():
    a=np.array([[.4],[.4],[.5]])
    b=a.copy();b[-1]=.9
    n=[1,1,1]
    assert combine(a,n)["cross"]==combine(b,n)["cross"] and combine(a,n)["mean"]!=combine(b,n)["mean"]
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-tr.H1);x[55,3]=9;y,b=source(t,x,o-tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(semantic(f),semantic(y))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-2*tr.H1);x=semantic(a)
    pred={k:q.copy() for k in ("base","cross","mean","weighted","latest","union")}
    adj=np.zeros(len(t),bool);mo=tr.month(t);years=mo.astype("datetime64[Y]")
    jury={};dissent=0
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        group=[train&(years==j) for j in np.unique(years[train])]
        group=[g for g in group if g.sum()>=720]
        if len(group)<3 or not ev.any():continue
        union=np.logical_or.reduce(group)
        assert not (union&ev).any() and np.all(t[union]<start-20*tr.H1)
        adj|=ev;jury[str(len(group))]=jury.get(str(len(group)),0)+int(ev.sum())
        v=np.stack([tr.fit(x,q,y,g,ev) for g in group])
        dissent+=int(((v>p[ev]).any(0)&~(v>p[ev]).all(0)).sum())
        for k,r in combine(v,[g.sum() for g in group]).items():pred[k][ev]=r
        pred["union"][ev]=tr.fit(x,q,y,union,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      jury_sizes_by_origin=jury,dissent=dissent,
      repairs=int((((pred["cross"]>p)==y)&((q>p)!=y)).sum()),
      harms=int((((pred["cross"]>p)!=y)&((q>p)==y)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
