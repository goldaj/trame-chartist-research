"""D1-467: cross-asset correlation changes sign by time scale."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.ethphase_source import MONTHS,load_month
PROTOCOL="a2e87b734bd12582b42dcefcad4e0afd4899aac0"
def gather(t,x,o,n):
    wanted=o[:,None]-np.arange(n-1,-1,-1)*tr.H1
    j=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    return x[j],(t[j]==wanted).all(1)
def glyph(r,e):
    a,b=r.reshape(-1,4,4),e.reshape(-1,4,4)
    h=(np.sign(a)*np.sign(b)).mean(2)
    s=np.sign(np.round(a.sum(2),12));u=np.sign(np.round(b.sum(2),12))
    g=s*u;d=g-h
    return np.c_[d.mean(1),(s*d).mean(1),(g*h<0).mean(1)]
def check():
    a=np.tile([3.,1.,-1.,-1.],(1,4));b=np.tile([3.,-1.,1.,1.],(1,4))
    z=glyph(a,b);assert z[0,2]==1 and z[0,0]==1.5
    assert (glyph(a,a)==0).all()
    t=np.arange(100)*tr.H1;v=np.arange(100);o=t[[90]]
    a,ok=gather(t,v,o-2*tr.H1,17);v[89:]*=30
    b,g=gather(t,v,o-2*tr.H1,17)
    assert a[0,-1]==88 and ok.all() and g.all();np.testing.assert_equal(a,b)
def run(out):
    check();folder=Path("input");root=Path(".")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    tape={};pins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    assert sorted(pins)==MONTHS
    for m in MONTHS:
        info,v=load_month(root/"ethphase_sources",m,False)
        assert info["sha256"]==pins[m] and not tape.keys()&v.keys()
        tape.update(v)
    et=np.array(sorted(tape));ep=np.array([tape[k] for k in et])
    dt,ref=tr.daily_record(root,38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);o=t-tr.DAY-2*tr.H1
    e,ek=gather(et,ep,o,17)
    c,ck=gather(ht,hx,o,17)
    ok=ek&ck
    r=np.round(np.diff(np.log(c[:,:,3]),axis=1),12);b=np.round(np.diff(np.log(e),axis=1),12)
    z,w=glyph(r,b),glyph(r,np.roll(b,5,axis=1))
    def ratio(a):
        s=abs(a).sum(1)
        return np.divide(a.sum(1),s,out=np.zeros(len(a)),where=s>0)
    m=np.c_[np.sign(r).mean(1),np.sign(b).mean(1),ratio(r),ratio(b)]
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,features in obs.items(): pred[kn][ev]=tr.fit(features,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,eth_evidence_sha256=pins,reference_sha256=ref,
      coverage=int(ok.sum()),adjustable=int(adj.sum()),
      differing_word_vs_rotate=int((z[adj]!=w[adj]).any(1).sum()),
      inversion_days=int((z[adj,2]>0).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
