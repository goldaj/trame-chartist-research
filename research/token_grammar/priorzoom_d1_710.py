"""D1-710: choose tomorrow's unequal token clauses from today's amplitude."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.rotationshelter_d1 import gather
PROTOCOL="dd9c4b03e53e086dfc894d239a15c218f10224a4"
def divide(a,b):
    return np.divide(a,b,out=np.zeros_like(a),where=b>1e-14)
def choose(previous):
    spread=np.log(previous[:,:,1]/previous[:,:,2])
    return spread[:,:12].sum(1)>spread[:,12:].sum(1)
def parse(today,width):
    a=np.log(today[:,:,:4]);out=[]
    for j,k in zip(np.cumsum((0,*width))[:-1],np.cumsum(width),strict=True):
        o,h,l,c=a[:,j:k,:].transpose(2,0,1)
        r=np.diff(np.c_[o[:,0],c],axis=1)
        s=(h-l).sum(1)
        out.extend((divide(r.sum(1),abs(r).sum(1)),divide(s-abs(c-o).sum(1),s),(c>o).mean(1)))
    return np.array(out).T
def use(today,start):
    a=parse(today,(2,4,8,10));b=parse(today,(10,8,4,2))
    return np.where(start[:,None],a,b)
def check():
    t=np.arange(75)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(len(t),1));o=t[[48]]
    x[37:49,1]*=2
    a,ok=gather(t,x,o,24);sel=choose(a);assert ok.all() and not sel.any()
    x[49:,1]*=3;b,g=gather(t,x,o,24);assert g.all()
    np.testing.assert_equal(choose(b),sel)
    x[25:37,1]*=4;c,_=gather(t,x,o,24);assert choose(c).all()
def run(out):
    check(); root=Path(".");folder=root/"input"
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(root,38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);e=t-tr.DAY
    x,a=gather(ht,hx,e,24);v,b=gather(ht,hx,e-tr.DAY,24);z,c=gather(ht,hx,e-8*tr.DAY,24)
    ok=a&b&c;sel=choose(v);lag=choose(z)
    mats={k:np.c_[m,sel] for k,m in dict(cross=use(x,sel),fixed=parse(x,(6,6,6,6)),
           reversed=use(x,~sel),lagged=use(x,lag)).items()}
    pred={k:q.copy() for k in ("base",*mats)}
    mo=tr.month(t);adj=np.zeros(len(t),bool)
    for h in np.unique(mo):
        start=int(h.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==h)
        if train.sum()<90 or not ev.any():continue
        assert t[train].max()<e[ev].min()
        adj|=ev
        for k,r in mats.items():pred[k][ev]=tr.fit(r,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      early_zoom=int((ok&sel).sum()),early_zoom_lagged=int((ok&lag).sum()),switches_from_lag=int((ok&(sel!=lag)).sum()),
      repairs_harms={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()},
      changed_vs_cross={k:int(np.sum((v>p)!=(pred["cross"]>p))) for k,v in pred.items()},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
