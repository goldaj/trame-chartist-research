"""Volume-separated cross-asset direction words from synchronous closed bars."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.ethphase_source import MONTHS,load_month
PROTOCOL="b44087f82eb6f9f93b354d9822f58e3e5f8e1f05"
def gather(t,x,o,n):
    wanted=o[:,None]-np.arange(n-1,-1,-1)*tr.H1
    j=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    return x[j],(t[j]==wanted).all(1)
def pack(r,b,u):
    f=[]
    for a in (u,~u):
        n=np.maximum(a.sum(1),1)
        f.extend(((r*a).sum(1)/n,(r*b*a).sum(1)/n))
    return np.column_stack(f)
def check():
    a=np.array([[1,-1,1,-1]]);b=np.ones_like(a)
    c=np.array([[True,False,True,False]])
    np.testing.assert_equal(pack(a,b,c),[[1,1,-1,-1]])
    np.testing.assert_equal(pack(a,b,np.roll(c,1,axis=1)),[[-1,-1,1,1]])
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
    e,ek=gather(et,ep,o,17);c,ck=gather(ht,hx,o,16)
    ok=ek&ck
    r=np.sign(np.diff(e,axis=1));b=np.sign(c[:,:,3]-c[:,:,0]);v=c[:,:,4]
    u=v>np.median(v,axis=1)[:,None]
    x=pack(r,b,u);f=pack(r,b,np.broadcast_to(np.arange(16)%2==1,u.shape))
    w=pack(r,b,np.roll(u,4,axis=1))
    m=np.c_[r.mean(1),b.mean(1),r[:,-1],b[:,-1]]
    obs=dict(cross=np.c_[m,x],fixed=np.c_[m,f],rotated=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,z in obs.items(): pred[kn][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,eth_evidence_sha256=pins,reference_sha256=ref,
      coverage=int(ok.sum()),adjustable=int(adj.sum()),accent_rate_pct=float(100*u[adj].mean()),
      word_diff_vs_rotated_pct=float(100*np.any(x[adj]!=w[adj],axis=1).mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
