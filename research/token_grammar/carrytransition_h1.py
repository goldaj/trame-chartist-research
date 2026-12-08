from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="8dbefc1df7521d2d5cb84a947f697f7959187765"
from research.s3r_exotic.carrywedge_h1_245 import source as funding,exact,PIN,BTC_PIN
STEP=8*tr.H1
def glyph(b,e):
    p=b*e
    return np.c_[(p<0).mean(1),(p[:,:-1]*p[:,1:]<0).mean(1),
                 ((p<0)*e).mean(1),p[:,-1]]
def windows(o,b,e):
    end=(o-2*tr.H1)//STEP*STEP
    wanted=end[:,None]-np.arange(8,-1,-1)*STEP
    a,c=exact(b,wanted),exact(e,wanted)
    ok=(np.isfinite(a)&np.isfinite(c)).all(1)
    def sig(z):
        d=z[:,4:]-np.median(z[:,:4],axis=1)[:,None]
        return np.nan_to_num(np.sign(np.round(d,12)))
    u,v=sig(a),sig(c)
    m=np.c_[u.mean(1),v.mean(1),(u!=0).mean(1),(v!=0).mean(1),(o-2*tr.H1-end)/STEP]
    return m,glyph(u,v),glyph(u,np.roll(v,2,axis=1)),end,ok
def check():
    s=np.array([[-1,1,1,0,-1.]])
    assert not np.array_equal(glyph(s,s),glyph(s,np.roll(s,2,axis=1)))
    b={i*STEP:i*.001 for i in range(20)};e=b.copy();o=np.array([12*STEP+2*tr.H1])
    out=windows(o,b,e);assert out[-1].all()
    e[13*STEP]=999
    for a,c in zip(out,windows(o,b,e)):np.testing.assert_equal(a,c)
    del e[10*STEP];assert not windows(o,b,e)[-1].any()
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    b,e=funding(Path("."));m,z,w,end,ok=windows(t-tr.H1,b,e)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      funding_pins=[PIN,BTC_PIN],settlements_adjusted=len(np.unique(end[adj])),
      differing_word_vs_rotate=int((z[adj]!=w[adj]).any(1).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
