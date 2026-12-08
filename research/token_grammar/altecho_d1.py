"""D1-494: cross-asset lagged responses around BTC accents."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.ethphase_source import MONTHS,load_month
PROTOCOL="d856e6f8d4319fe3adeaaaedfe5ad8da18b7a89a"
def gather(t,x,o,n):
    wanted=o[:,None]-np.arange(n-1,-1,-1)*tr.H1
    j=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    return x[j],(t[j]==wanted).all(1)
def encode(b,r):
    j=np.argsort(-abs(b[:,:-1]),axis=1,kind="stable")[:,:2]
    h=np.take_along_axis(np.sign(b),j,1)
    w=np.roll(r,5,axis=1)
    np.testing.assert_equal(np.sort(r,axis=1),np.sort(w,axis=1))
    return np.c_[np.sign(b).mean(1),r.mean(1),h,np.sign(b[:,-1]),r[:,-1]],h*np.take_along_axis(r,j+1,1),h*np.take_along_axis(r,j,1),h*np.take_along_axis(w,j+1,1)
def check():
    b=np.array([[4,0,-3,*[0]*13]])
    r=np.array([[-1,1,1,-1,*[0]*12]])
    _,x,y,_=encode(b,r)
    np.testing.assert_equal(x,[[1,1]]);np.testing.assert_equal(y,[[-1,-1]])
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
    c,ck=gather(ht,hx,o,16)
    ok=ek&ck
    r=np.sign(np.round(np.diff(np.log(e),axis=1),12))
    b=np.round(np.log(c[:,:,3]/c[:,:,0]),12)
    m,z,w,f=encode(b,r)
    obs=dict(cross=np.c_[m,z],simultaneous=np.c_[m,w],rotate=np.c_[m,f],margins=m)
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
      differing_word_vs_simultaneous=int((z[adj]!=w[adj]).any(1).sum()),
      differing_word_vs_rotate=int((z[adj]!=f[adj]).any(1).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
