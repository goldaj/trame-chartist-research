"""D1-627: settled funding meets pre/post relative spot, without boundary quote."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.ethphase_source import MONTHS,load_month
from research.s3r_exotic.carrywedge_h1_245 import source,STEP,PIN,BTC_PIN
PROTOCOL="c5ca049ac2161c8942cf6cb7e48d044ce46caa8e"
def gather(t,x,o,n):
    wanted=o[:,None]-np.arange(n-1,-1,-1)*tr.H1
    j=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    return x[j],(t[j]==wanted).all(1)
def encode(o,st,spot,btc,eth):
    end=(o-10*tr.H1)//STEP*STEP
    k=end[:,None]-np.arange(6,-1,-1)*STEP
    z=np.array([[eth.get(int(i),np.nan)-btc.get(int(i),np.nan) for i in row] for row in k])
    known=np.isfinite(z).all(1);z=np.sign(np.where(known[:,None],z,0))
    k=k[:,1:];n=len(k)
    j=k[:,:,None]+tr.H1*np.array([-7,-1,1,7])[None,None,:]
    ix=np.minimum(np.searchsorted(st,j),len(st)-1);ok=known&(st[ix]==j).all((1,2))
    values=np.log(spot[ix]);pre=np.sign(np.round(values[:,:,1]-values[:,:,0],12))
    post=np.sign(np.round(values[:,:,3]-values[:,:,2],12))
    s=z[:,1:];lag=z[:,:-1]
    margins=np.c_[s.mean(1),abs(s).mean(1),pre.mean(1),abs(pre).mean(1),
        post.mean(1),abs(post).mean(1),s[:,-1],post[:,-1]]
    def pack(a,b,c):
        cross=b*c<0
        return np.c_[(a*b).mean(1),(a*c).mean(1),cross.mean(1),(a*c*cross).mean(1)]
    f=dict(cross=np.c_[margins,pack(s,pre,post)],delayed=np.c_[margins,pack(lag,pre,post)],
           instant=np.c_[margins,pack(s,post,post)],margins=margins)
    return f,ok
def check():
    t=np.arange(100)*tr.H1;spot=np.exp(np.linspace(0,.1,100))
    rate=np.arange(0,100,8)*tr.H1;eth=dict.fromkeys(rate,1.);btc=dict.fromkeys(rate,0.)
    o=np.array([90*tr.H1]);v,a=encode(o,t,spot,btc,eth);assert a.all()
    np.testing.assert_equal(v["cross"][0,-4:],[1.,1.,0.,0.])
    spot[88:]*=30;eth[88*tr.H1]=-1
    w,b=encode(o,t,spot,btc,eth);assert b.all();np.testing.assert_equal(v,w)
    del eth[80*tr.H1];assert not encode(o,t,spot,btc,eth)[1].any()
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
    obs,ok=encode(t-tr.DAY,et,ep,*source(root));a=obs["cross"]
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
      eth_funding_pin=PIN,btc_funding_pin=BTC_PIN,
      with_inversions=int((a[adj,-2]>0).sum()),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},
      pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
