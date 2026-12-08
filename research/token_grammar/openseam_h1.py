"""H1-728: cross-venue opening-seam alignment without price-level comparison."""
from hashlib import sha256
import json
from research.token_grammar.venueglyph_h1 import tape,window
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="8167f75702d8e699ba63c7abe78dc1b1ca98c2fc"
def signal(x,prev):
    op,hi,lo,cl=x.transpose(2,0,1)
    g=np.round(op-prev,12);s=np.round(hi-lo,12)
    return np.sign(g)*((s>0)&(abs(g)>.1*s)),np.sign(np.round(cl-op,12))
def fields(x,prev,z,zprev):
    a,b=signal(x,prev);c,d=signal(z,zprev)
    def block(z):return z.reshape(-1,4,4).mean(2)
    m=np.c_[block(abs(a)),block(abs(c)),block(b),block(d)]
    def pack(k):return np.c_[m,block(k),block(k*b)]
    return dict(cross=pack((a==c)&(a!=0)),solo=pack(a!=0),
                rotated=pack((a==np.roll(c,3,axis=1))&(a!=0)),margins=m)
def check():
    x=np.array([[[0.,1.,0.,.1],[0.,1.,0.,.1]]])
    a,b=signal(x,np.array([[.09,.11]]))
    np.testing.assert_equal(a,[[0,-1]])
    np.testing.assert_equal(a,signal(x+np.log(5),np.array([[.09,.11]])+np.log(5))[0])
    t=np.arange(1,21)*tr.H1;tp={k:(10.,14.,8.,12.) for k in t}
    z,ok=window(np.array([t[16],t[17]]),tp,17);assert ok.all();tp.pop(t[17])
    zz,ok=window(np.array([t[16],t[17]]),tp,17)
    np.testing.assert_equal(ok,[True,False]);np.testing.assert_equal(z[0],zz[0])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,st=source(ht,hx,end);prev,sp=source(ht,hx,end-tr.H1);tp,pins,invalid=tape(Path("crossvenue02"));v,bn=window(end,tp,17)
    ok=st&sp&bn
    z=np.log(np.where(bn[:,None,None],v[:,::-1,:],1.))
    fs=fields(x,prev[:,:,3],z[:,1:],z[:,:-1,3])
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==m)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,binance_pins=pins,binance_invalid_rows=invalid,agree_present=int((fs['cross'][adj,16:20]>0).any(1).sum()),solo_present=int((fs['solo'][adj,16:20]>0).any(1).sum()),coverage=int(ok.sum()),adjustable=int(adj.sum()),
            feature_rows_changed={k:int(np.any(v[adj,16:]!=fs["cross"][adj,16:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

