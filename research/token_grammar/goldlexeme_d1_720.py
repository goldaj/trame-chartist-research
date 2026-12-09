"""D1-720: public aggregate benchmark of typed USD/gold disagreements."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as ref
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
PROTOCOL="be0e1502591edf6d4f1765dcc45e56528bb91ed9"
def word(x,v,relative=True):
    a=np.sign(np.round(x,12))
    b=np.sign(np.round(v,12)) if relative else np.where(abs(x)>.01,-a,a)
    z=np.column_stack([(a==j)&(b==k) for j,k in ((1,1),(1,-1),(-1,1),(-1,-1))]).astype(float)
    return z,(z[:,1]-z[:,2])[:,None]
def test():
    z,d=word(np.array([.01,.01,0,-.01]),np.array([.005,-.01,0,.01]))
    assert z.tolist()==[[1,0,0,0],[0,1,0,0],[0,0,0,0],[0,0,1,0]]
    assert d[:,0].tolist()==[0,1,0,-1]
    a=np.array([100.,102.,99.,110.]); t=np.arange(4)*tr.H1; g=t[:3]
    x,b,k=ref.on_grid(g,t,a,0);a[-1]*=18
    np.testing.assert_array_equal(x,ref.on_grid(g,t,a,0)[0])
def run(root,out):
    test()
    bt,bp,gt,gp,src=ref.build(root)
    dt,sha=tr.daily_record(root,38)
    assert len(dt["t"])==1826
    t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert t.max()<tr.END
    grid=t[:,None]-2*tr.DAY-np.arange(16,-1,-1)*tr.DAY
    b,a,_=ref.on_grid(grid,bt,bp,0)
    g,ok,age=ref.on_grid(grid,gt,gp,6*tr.H1)
    old,ko,_=ref.on_grid(grid-7*tr.DAY,gt,gp,6*tr.H1)
    covered=(a&ok&ko).all(1)
    ret=lambda z:z[:,-1]-z[:,-2]
    bx=ret(b);gx=ret(b-g);lx=ret(b-old)
    cross,d=word(bx,gx)
    fs=dict(cross=cross,usd=word(bx,bx)[0],amplitude=word(bx,bx,False)[0],divergence=d,lagged=word(bx,lx)[0],ratio719=ref.desc(b-g))
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t);train_rows={}
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=covered&(t<start-20*tr.DAY);ev=covered&(mo==m)
        if train.sum()<90 or not ev.any():continue
        assert t[train].max()<grid[ev,-1].min()
        adj|=ev;train_rows[str(m)]=int(train.sum())
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.sum()==334
    matches={k:v[adj] for k,v in pred.items()}
    repairs={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()}
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),reference_sha256=sha,
      train_rows=train_rows,adjustable=int(adj.sum()),covered=int(covered.sum()),counts=cross[adj].sum(0).astype(int).tolist(),
      amplitude_counts=fs["amplitude"][adj].sum(0).astype(int).tolist(),repairs_harms=repairs,
      matched=summary(t[adj],y[adj],p[adj],matches),pooled=summary(t,y,p,pred),**src)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    run(Path("."),Path(sys.argv[1]))
