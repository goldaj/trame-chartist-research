"""H1-875: train on separate vintages and audit signs of residuals."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="ba1c3b11c35746e52bb39ef784e6d1c9d7cdc6d6"
from research.token_grammar.pivotalcast_h1_868 import check as primitive_check,make


def votes(z):
    same=(z>0).all(1)|(z<0).all(1)
    u=z.mean(1)
    return dict(mean=u,median=np.median(z,axis=1),unanim=np.where(same,u,0.)),same


def check():
    primitive_check()
    z=np.array([[.2,.1,.3,-.4],[.2,.1,.3,.4],[-.2,-.1,-.3,0]])
    a,g=votes(z)
    np.testing.assert_equal(g,[False,True,False])
    np.testing.assert_allclose(a["mean"],[.05,.25,-.15])
    np.testing.assert_allclose(a["unanim"],[0,.25,0])


def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-3*tr.H1
    mat,complete=make(mt,mx,end)
    ok=oo&complete
    embargo=stamp("2017-01-01")-20*tr.H1
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&ok
    rich=(ts<embargo)&ok
    adj=ok[ii];pp={"base":q.copy()};counts={};agreement={}
    assert rich.sum()>short.sum()>15000 and adj.any()
    features=mat["full"];closed=features[:,0]>0;c=closed[ii]&adj
    selected=ii[c]
    yr=ts.astype("datetime64[s]").astype("datetime64[Y]").astype(str)
    yy_indices=np.flatnonzero(rich&closed)
    groups={"vintage":[rich&closed&(yr==k) for k in ("2013","2014","2015","2016")],
        "clock":[np.isin(np.arange(len(ts)),yy_indices[k::4]) for k in range(4)]}
    for label,train in (("long",rich),("short",short)):
        k="pool_"+label
        pp[k]=q.copy();pp[k][c]=np.clip(q[c]+.5*fit(features,yy,train&closed,selected),0,1)
    for label,g in groups.items():
        counts[label]=[int(x.sum()) for x in g]
        membership=np.stack(g)
        assert np.array_equal(membership.sum(0),rich&closed)
        assert min(counts[label])>=100
        x=np.column_stack([fit(features,yy,m,selected) for m in g])
        models,same=votes(x)
        agreement[label]=int(same.sum())
        for method,vec in models.items():
            k=label+"_"+method
            pp[k]=q.copy();pp[k][c]=np.clip(q[c]+.5*vec,0,1)
    pp["cross"]=pp.pop("vintage_unanim")
    desc=dict(closures=int(c.sum()),chronological_train_coverage=counts,unanimity=agreement)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
