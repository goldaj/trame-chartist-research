"""H1-821: first change of relative return order under gold numeraire."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as ref
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
PROTOCOL="740c5007e6be8d0ad376b969e2b94a0125092135"
def pack(b,g,mode="order"):
    if b.shape!=g.shape:raise ValueError("unmatched input")
    raw=np.round(np.diff(b,axis=1),12)
    once=np.round(np.diff(b-g,axis=1),12)
    dr=np.round(np.diff(raw,axis=1),12)
    dg=np.round(np.diff(once,axis=1),12)
    if mode=="order":hit=(dr*dg<0)
    elif mode=="sign":hit=(raw[:,1:]*once[:,1:]<0)
    else:
        hit=np.zeros_like(dr,dtype=bool);hit[:,4]=True
    j=hit.argmax(1); ok=hit.any(1);r=np.arange(len(b))
    m=raw[r,j+1]; prev=raw[r,j]
    s=np.maximum(abs(m)+abs(prev),1e-14)
    out=np.c_[ok,(j+2)/12,np.sign(m),np.sign(dr[r,j]),abs(dr[r,j])/s]
    return np.where(ok[:,None],out,0)

def check():
    b=np.array([[0,1,3,7]],float)
    g=np.array([[0,0,1.5,2]],float)
    w=pack(b,g);assert w[0,0]==1 and w[0,1]==2/12
    assert pack(b,g,"sign")[0,0]==0
    np.testing.assert_array_equal(w,pack(b[:,:3],g[:,:3]))
    assert pack(b,np.zeros_like(b))[0,0]==0

def run(out):
    check();root=Path(".")
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    grid=t[:,None]-3*tr.H1-np.arange(12,-1,-1)*tr.H1
    bt,bp,gt,gp,src=ref.build(root)
    b,bo,_=ref.on_grid(grid,bt,bp,0);g,go,_=ref.on_grid(grid,gt,gp,0)
    old,oo,_=ref.on_grid(grid-7*tr.DAY,gt,gp,0)
    cut=(bo&go&oo).all(1)
    assert grid[cut].min()>=int(np.datetime64("2020-09-01","s").astype(int))
    fs=dict(cross=pack(b,g),shifted=pack(b,old),sign=pack(b,g,"sign"),fixed=pack(b,g,"fixed"))
    pred={k:q.copy() for k in ("base",*fs)};mo=tr.month(t);adj=np.zeros(len(t),bool);months={}
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        ev=cut&(mo==m);train=cut&(t<start-20*tr.H1)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        months[str(m)]=dict(training=int(train.sum()),validation=int(ev.sum()))
        for k,v in fs.items():pred[k][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any()
    diag={}
    for k,v in fs.items():
        w=v[adj];ends=w[:,0]>0
        diag[k]=dict(closed=int(ends.sum()),median_hour=float(np.median(w[ends,1])*12) if np.any(ends) else None)
    a=fs["cross"][adj];b=fs["shifted"][adj];s=fs["sign"][adj]
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=base,monthly=months,diagnostics=diag,
      rank_flip_without_any_sign_flip=int(((a[:,0]==1)&(s[:,0]==0)).sum()),
      changed_cut_shifted=int((a[:,1]!=b[:,1]).sum()),coverage=int(cut.sum()),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}),pooled=summary(t,y,p,pred),**src)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)

if __name__=="__main__":
    run(Path(sys.argv[1]))
