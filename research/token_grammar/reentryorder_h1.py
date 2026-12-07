"""A matched control permutes completed excursion durations within sign."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.reentry_h1 import parse,inputs,check as check_parent
PROTOCOL="f884cea419355a2ecc0b73824585408011762da2"

def descriptor(d):
    if len(d)<2:
        return [0.,0.]
    return [(d[-1]-d[0])/58,d[-1]/sum(d)]

def durations(z):
    rng=np.random.default_rng(20261207)
    live=[]; shuffled=[]; differences=[]; numbers=[]; totals=[]
    for row in z:
        mark=np.r_[0,np.flatnonzero(row[1:]!=row[:-1])+1,len(row)]
        starts=mark[:-2]
        lengths=np.diff(mark)[:-1] # terminal run is not closed
        labels=row[starts]
        real=[]; alt=[]; changed=[]; count=[]; total=[]
        for sign in (-1,1):
            d=lengths[labels==sign]
            e=rng.permutation(d) if len(d)>1 else d
            assert np.array_equal(np.sort(d),np.sort(e))
            real.extend(descriptor(d)); alt.extend(descriptor(e))
            changed.append(not np.array_equal(d,e))
            count.append(len(d)); total.append(int(d.sum()))
        live.append(real);shuffled.append(alt);differences.append(any(changed));numbers.append(count);totals.append(total)
    return tuple(map(np.asarray,(live,shuffled,differences,numbers,totals)))

def check():
    check_parent()
    a=np.array([[1,1,1,0,1,0,0,-1]])
    x,w,changed,n,k=durations(a)
    assert n.tolist()==[[0,2]] and k.tolist()==[[0,4]]
    assert x[0,2]==-2/58 and x[0,3]==1/4

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    pins=tr.validate_minute_sources(folder,Path("input-manifest.json"))
    dt,ref=tr.hourly(Path("."),54); t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1); mt,mx=read("M1",folder,60); o=t-tr.H1
    a,aa=tr.take(ht,hx[:,3],o-tr.H1,tr.H1,6)
    b,bb=tr.take(mt,mx[:,3],o-120,60,58)
    ok=aa&bb
    z,marg=inputs(a,b)
    u,c,g=parse(z)
    d,dd,changed,n,totals=durations(z)
    assert np.array_equal(c,n)
    np.testing.assert_allclose(totals,58*u[:,2:4]*np.maximum(c,1))
    obs=dict(cross=np.c_[marg,u,d],placebo=np.c_[marg,u,dd],unordered=np.c_[marg,u])
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1); ev=ok&(mo==month)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for k,s in obs.items(): pred[k][ev]=tr.fit(s,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    original=np.load("exotic426/a/private_predictions.npz")
    np.testing.assert_array_equal(t,original["t"])
    np.testing.assert_array_equal(pred["unordered"],original["cross"])
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,m1_sha256=pins,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                closed_counts_lower_upper=n[adj].sum(0).tolist(),total_closed_length_by_sign=totals[adj].sum(0).tolist(),
                exact_unordered_parent_replay=True,open_count=int((adj&(g>0)).sum()),
                rows_with_two_or_more=int((adj&(n>=2).any(1)).sum()),changed_duration_order=int((adj&changed).sum()),
                different_features=int((adj&(d!=dd).any(1)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
