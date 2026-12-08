"""Pairwise ballots from upper and lower candle boundaries."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import check as check_source
PROTOCOL="2fbf9a96581dcf54d10d69b9c376011b4cdb819f"
SEED=20261208

def glyph(a,close=False):
    L=np.log(a[:,:,3] if close else a[:,:,2])
    H=np.log(a[:,:,3] if close else a[:,:,1])
    i,j=np.triu_indices(16,1)
    lo=np.sign(np.round(L[:,j]-L[:,i],12));hi=np.sign(np.round(H[:,j]-H[:,i],12))
    up=(lo>0)&(hi>0);down=(lo<0)&(hi<0)
    vote=up.astype(int)-down.astype(int)
    wide=(hi>0)&(lo<0);narrow=(hi<0)&(lo>0)
    conflict=wide|narrow
    spread=wide.astype(int)-narrow.astype(int)
    return np.column_stack([v[:,k].mean(1) for v in (vote,conflict,spread)
                             for k in (slice(None),j==15)])

def source(t,x,origin):
    wanted=(origin-2*tr.H1)[:,None]-np.arange(15,-1,-1)*tr.H1
    i=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    return x[i],(t[i]==wanted).all(1)

def check():
    check_source()
    t=np.arange(80)*tr.H1
    x=np.arange(1.,81.)[:,None]*np.array([[10.,14.,9.,11.,1.]])
    o=t[[62]]
    a,ok=source(t,x,o);assert ok.all()
    np.testing.assert_equal(glyph(a),[[1,1,0,0,0,0]])
    np.testing.assert_equal(glyph(a*5),glyph(a))
    b=a.copy();b[0,-1,2]=1.
    assert glyph(b)[0,1]==0 and glyph(b)[0,3]==1 and glyph(b)[0,5]==1
    x[61:]*=10
    np.testing.assert_equal(source(t,x,o)[0],a)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.DAY)
    z=glyph(a);f=glyph(a,True)
    ret=np.sign(np.round(np.log(a[:,:,3]/a[:,:,0]),12))
    span=np.log(a[:,:,1]/a[:,:,2])
    rel=np.clip(span/np.maximum(np.median(span,axis=1,keepdims=True),1e-14),0,4)/4
    m=np.c_[ret.mean(1),ret[:,-1],rel.mean(1),rel[:,-1]]
    obs=dict(cross=np.c_[m,z],close=np.c_[m,f],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,v_ in obs.items(): pred[kn][ev]=tr.fit(v_,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v_[~adj],q[~adj]) for v_ in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      pair_disagreement_pct=float(100*z[adj,2].mean()),
      terminal_pair_disagreement_pct=float(100*z[adj,3].mean()),
      terminal_ballot_changed_pct=float(100*(z[adj,1]!=f[adj,1]).mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
