"""H1-793: swap chart input venue without swapping market label."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.signedloop_h1_791 import fields,check
from research.token_grammar.venueglyph_h1 import tape,window
from research.token_grammar.wickchoir import read,summary
PROTOCOL="9da495863d2f497679006efdfad623475cc44b37"
def transfer(z,x,q,y,train,ev):
    a=z[train];mu=a.mean(0);sd=np.maximum(1.,a.std(0))
    u=(a-mu)/sd
    f=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y[train]-q[train])/len(u))
    return np.clip(q[ev]+.5*((x[ev]-mu)/sd)@f,0,1)
def run(out):
    check();root=Path(".");folder=root/"input"
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(root,54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-3*tr.H1
    x,a=source(ht,hx,end);tp,pins,invalid=tape(root/"crossvenue02")
    v,b=window(end,tp,16);ok=a&b
    mx,s,_=fields(x);mv,u,_=fields(np.log(np.where(b[:,None,None],v[:,::-1,:],1.)))
    sx=np.c_[mx,s];bv=np.c_[mv,u]
    pred={k:q.copy() for k in ("base","cross","st_st","bn_bn","bn_st","margins")}
    combos=dict(cross=(sx,bv),st_st=(sx,sx),bn_bn=(bv,bv),bn_st=(bv,sx),margins=(mx,mv))
    mo=tr.month(t);adj=np.zeros(len(t),bool)
    for h in np.unique(mo):
        start=int(h.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==h)
        if train.sum()<720 or not ev.any():continue
        assert t[train].max()<t[ev].min()
        adj|=ev
        for k,(g,j) in combos.items():pred[k][ev]=transfer(g,j,q,y,train,ev)
        np.testing.assert_array_equal(pred["st_st"][ev],tr.fit(sx,q,y,train,ev))
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    same=np.sign(s[adj])==np.sign(u[adj])
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      bitstamp_h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      binance_pins=pins,binance_invalid_rows=invalid,all_four_areas_same_sign=int(same.all(1).sum()),
      mean_area_sign_agreement=float(same.mean()),mean_abs_area_disagreement=float(abs(s[adj]-u[adj]).mean()),
      repairs_harms={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()},
      changed_vs_cross={k:int(np.sum((v>p)!=(pred["cross"]>p))) for k,v in pred.items()},
      pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
