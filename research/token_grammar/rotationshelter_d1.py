"""D1-623: relative excursion selects an absolute-price clause."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.ethphase_source import MONTHS,load_month
PROTOCOL="95cbacb6950d2cdd0b33d67fa0c32f4feb73422a"
def gather(t,x,o,n):
    wanted=o[:,None]-np.arange(n-1,-1,-1)*tr.H1
    j=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    return x[j],(t[j]==wanted).all(1)
def fields(b,e,amp,selector):
    j=abs(selector).argmax(1);i=np.arange(len(b))
    efficiency=np.divide(b,amp,out=np.zeros_like(b),where=amp>0)
    return np.c_[np.sign(e[i,j]),np.sign(b[i,j]),efficiency[i,j],
                efficiency[i,j]-(efficiency.sum(1)-efficiency[i,j])/3],j
def check():
    b=np.array([[.4,.1,.3,0.]])
    e=np.array([[0.,.8,-.4,.1]])
    x,j=fields(b,e,b+.1,e);n,k=fields(b,e,b+.1,b)
    assert j[0]==1 and k[0]==0 and x[0,0]==1 and n[0,0]==0
    assert fields(b,e,b+.1,np.ones_like(b))[1][0]==0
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
    w=c.reshape(len(t),4,4,5)
    b=np.round(np.log(w[:,:,3,3]/w[:,:,0,0]),12)
    z=np.round(np.diff(np.log(e[:,::4]),axis=1),12)
    amp=np.log(w[:,:,:,1]/w[:,:,:,2]).sum(2)
    m=np.c_[b.mean(1),abs(b).mean(1),z.mean(1),abs(z).mean(1),b[:,-1],z[:,-1]]
    a,aj=fields(b,z,amp,z);u,uj=fields(b,z,amp,b)
    rz=np.roll(z,1,axis=1);v,vj=fields(b,rz,amp,rz)
    obs=dict(cross=np.c_[m,a],btc=np.c_[m,u],rotate=np.c_[m,v],margins=m)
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
      phase_different={k:int((aj[adj]!=j[adj]).sum()) for k,j in (("btc",uj),("rotate",vj))},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},
      pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
