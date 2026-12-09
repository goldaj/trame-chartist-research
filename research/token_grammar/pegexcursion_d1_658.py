"""D1-658: closed and still-open spot stablecoin-ratio excursions."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.pegstress_h1_238 import source as peg_source, PIN
from research.s3r_exotic.perpdistance_h1_230 import exact
PROTOCOL="cf98ff3d19062665710c483953d914fe05d13dbb"
def windows(o,tape):
    want=o[:,None]-np.arange(24,0,-1)*tr.H1
    a=exact(tape,want);ok=(np.isfinite(a)&(a>0.)).all(1)
    return np.clip(np.round(1000*np.log(np.where(ok[:,None],a,1.)),10),-1,1),ok
def mark(x):
    return np.where(x>.1,1,np.where(x<-.1,-1,0))
def excursions(x):
    a=mark(x);last=a[:,-1];open_age=np.cumprod(a[:,::-1]==last[:,None],axis=1).sum(1)*(last!=0)
    plus=(a==1).sum(1)-open_age*(last==1)
    minus=(a==-1).sum(1)-open_age*(last==-1)
    return np.c_[plus,minus,open_age*last]/24
def fields(x,v,s):
    a=mark(x);b=excursions(x);r=excursions(x[:,::-1]);old=excursions(v)
    m=np.c_[x[:,-1],x.mean(1),abs(x).mean(1),(a==1).mean(1),(a==-1).mean(1),s]
    np.testing.assert_allclose(b[:,0]+np.maximum(b[:,2],0),m[:,3],atol=1e-14)
    np.testing.assert_allclose(b[:,1]+np.maximum(-b[:,2],0),m[:,4],atol=1e-14)
    return dict(cross=np.c_[m,b,b*s[:,None]],rotated=np.c_[m,r,r*s[:,None]],
                delayed=np.c_[m,old,old*s[:,None]],margins=m)
def check():
    w=np.zeros((1,24));w[0,[0,1,6,22,23]]=[.2,.2,-.4,-.4,-.4]
    np.testing.assert_allclose(excursions(w),np.array([[2,1,-2]])/24)
    np.testing.assert_allclose(excursions(w[:,::-1]),np.array([[0,3,2]])/24)
    o=np.array([60*tr.H1]);tape={h*tr.H1:1.0003 for h in range(90)}
    a,b=windows(o,tape);tape[o[0]]=0.9;c,d=windows(o,tape)
    assert b.all() and d.all();np.testing.assert_equal(a,c)
    del tape[o[0]-tr.H1];assert not windows(o,tape)[1].any()
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    x,ok=source(ht,hx,end);tape=peg_source(Path("."));o=t-tr.DAY;v,a=windows(o,tape);z,b=windows(o-tr.DAY,tape);ok&=a&b
    s=np.sign(np.round(x[:,-1,3]-x[:,-1,0],12));fs=fields(v,z,s)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,peg_month_manifest_sha256=PIN,months_adjusted=len(np.unique(mo[adj])),reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
            feature_rows_changed={k:int(np.any(v[adj,6:]!=fs["cross"][adj,6:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:w[adj] for k,w in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

