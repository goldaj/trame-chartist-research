"""Reconstruct D1-504 interaction masks and score exact ceilings, without fitting."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import trifamilytoken_d1 as tri
from research.token_grammar import triscope as tr
PROTOCOL="fef6c58a1bc25c633f95e2566bd6f74731492b7c"
def fixture():
    x=np.c_[np.ones(5),[0,0,1,1,1]];y=np.array([-1,-1,1,1,1])
    fit=lambda z:np.linalg.solve(z.T@z+np.eye(z.shape[1]),z.T@y)
    p=x[:,:1]@fit(x[:,:1]);q=x@fit(x)
    mask=x[:,1]!=0
    assert (p[~mask]>0).all() and (q[~mask]<0).all()
    fixed=p.copy()
    fixed[mask]+=x[mask,1]*(x[mask,1]@(y-p)[mask])/(1+(x[mask,1]**2).sum())
    np.testing.assert_array_equal(fixed[~mask],p[~mask])
def run():
    fixture();root=Path(".");folder=Path("input");out=Path("daily504/a")
    old=json.loads((out/"metrics.json").read_bytes());archive=out/"private_predictions.npz"
    assert old["protocol"]==tri.P and old["pin_h1"]==tr.SOURCE
    assert old["implementation_sha256"]==sha256(Path(tri.__file__).read_bytes()).hexdigest()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(root,38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert ref==old["reference_sha256"] and len(t)==1826 and t.max()<tr.END
    arch=np.load(archive);adj=arch["adjustable"]
    for k,v in (("t",t),("y",y),("prior",p),("base",q)): np.testing.assert_array_equal(arch[k],v)
    cross,add=arch["cross"],arch["additive"]
    ht,hx=tri.read("H1",folder,tr.H1);o=t-tr.DAY;end=o-2*tr.H1
    price,ok=tri.gather(ht,hx,end,16);assert not (adj&~ok).any()
    _,z,_=tri.wk.encode(np.log(price[:,:,:4]));w=z[:,2]
    eth={}
    for month in tri.MONTHS:
        info,v=tri.load_month(root/"ethphase_sources",month,False)
        assert info["sha256"]==old["pin_eth"][month] and not eth.keys()&v.keys()
        eth.update(v)
    e0,ec=map(np.asarray,zip(*sorted(eth.items())))
    e,ke=tri.gather(e0,ec,end,17);f,kf=tri.gather(e0,ec,end-tr.DAY,17);gm=ke&kf
    d=np.round(np.log(price[:,:,3]/price[:,:,0]),12)
    _,ez,_,_=tri.et.encode(d,np.sign(np.round(np.diff(np.log(e),axis=1),12)))
    E=tri.masked(ez.mean(1),gm)
    bs=Path("daily496/a/private_editions.json").read_bytes()
    ev=Path("daily496/a/metrics.json").read_bytes()
    assert sha256(bs).hexdigest()==old["pin_bls"] and sha256(ev).hexdigest()==old["pin_bls_audit"]
    rows=json.loads(bs)
    g=np.array([x["gate"][:10] for x in rows],dtype="datetime64[s]").astype(int)
    months=np.array([x["day"] for x in rows],dtype="datetime64[M]").astype(int)
    x,bb,edition=tri.pl.design(o,g,months,np.array([j["deltas"] for j in rows]))
    B=tri.masked(x["cross"][:,-2],bb)
    nz=tri.mul(w,E,B)!=0
    assert [int((adj&g).sum()) for g in (gm,bb,gm&bb,nz[:,-1])]==[old[k] for k in ("eth_available","bls_available","jointly_available","triple_nonzero")]
    dc=cross>p;da=add>p;db=q>p;yy=y.astype(bool);mo=tr.month(t);change=dc!=da
    assert int(change.sum())==old["changed_vs_additive"] and not (change&~adj).any()
    masks={"any":nz.any(1),"none":~nz.any(1),"triple":nz[:,3],"off_triple":~nz[:,3],
           "price_eth":nz[:,0],"price_bls":nz[:,1],"eth_bls":nz[:,2],"joint":gm&bb,"off_joint":~(gm&bb)}
    def ba(d):return .5*(d[yy].mean()+(~d[~yy]).mean())
    def ceiling(d,s):return ba(np.where(s,yy,d))
    def section(s):
        s=s&adj
        return dict(n=int(s.sum()),months=len(np.unique(mo[s])),bls_editions=len(np.unique(edition[s&bb])),
           probability_changes=int((s&(cross!=add)).sum()),decision_changes=int((s&change).sum()),
           repairs=int((s&change&(dc==yy)).sum()),damages=int((s&change&(dc!=yy)).sum()),
           additive_ceiling=ceiling(da,s),twin_ceiling=ceiling(db,s))
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      prior_archive_sha256=sha256(archive.read_bytes()).hexdigest(),prior_protocol=tri.P,reference=ref,
      total=len(t),class_counts=np.bincount(y.astype(int),minlength=2).tolist(),n_changed=int(change.sum()),
      sections={k:section(v) for k,v in masks.items()},additive=ba(da),twin=ba(db))
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
