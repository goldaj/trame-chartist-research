"""H1-775: transfer venue resolution grammar to H+1."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.venueglyph_h1 import tape
from research.s3r_exotic.binance_flows import window

PROTOCOL="5e978476d8a7139d25a35f222c743e23dace7fa1"
def catch(a,b):
    opp=a[:,:-1]*b[:,:-1]<0
    close=(a[:,1:]==b[:,1:]) & (a[:,1:]!=0)
    return np.stack([(opp&close&(a[:,1:]==s)&(lead[:,:-1]==s)).mean(1)
                     for lead in (a,b) for s in (-1,1)],1)
def fields(x,z):
    a=np.sign(np.diff(x[:,:,3],axis=1));b=np.sign(np.diff(z[:,:,3],axis=1))
    agg=[*( (v==s).mean(1) for v in (a,b) for s in (-1,0,1)),(a*b<0).mean(1),
         *(( (v[:,:-1]==s)&(v[:,1:]==u)).mean(1) for v in (a,b) for s in (-1,0,1) for u in (-1,0,1))]
    m=np.stack(agg,1); c=catch(a,b)
    return dict(cross=np.c_[m,c],symmetric=np.c_[m,c[:,:2]+c[:,2:]],
                reverse=np.c_[m,catch(a[:,::-1],b[:,::-1])],margins=m)
def check():
    a=np.array([[-1,-1,1,-1,-1]]);b=np.array([[1,-1,-1,-1,1]])
    np.testing.assert_array_equal(catch(a,b)*4,[[1.,0.,1.,0.]])
    np.testing.assert_array_equal(catch(a,b).sum(1),[.5])
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(100,1))
    o=t[[60]]-2*tr.H1;f,g=source(t,x,o);x[59:,:4]*=10;ff,gg=source(t,x,o)
    assert g.all() and gg.all()
    for k,v in fields(f,f).items():np.testing.assert_equal(v,fields(ff,ff)[k])
    d={k:(10.,14.,8.,12.) for k in t}
    z,bn=window(o,d,16);d[t[59]]=(20.,28.,16.,24.)
    zz,bnn=window(o,d,16)
    assert bn.all() and bnn.all()
    np.testing.assert_equal(z,zz)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,st=source(ht,hx,end);tp,pins,invalid=tape(Path("crossvenue02"));v,bn=window(end,tp,16)
    ok=st&bn
    fs=fields(x,np.log(np.where(bn[:,None,None],v[:,::-1,:],1.)))
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        hist=np.flatnonzero(ok&(t<start-20*tr.H1))[-1440:];ev=ok&(mo==m)
        train=np.zeros(len(t),bool);train[hist]=True
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,binance_pins=pins,binance_invalid_rows=invalid,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      windows_with_resolution=int(np.sum(fs["cross"][adj,-4:].sum(1)>0)),
      counts_by_place_and_sign=np.rint(fs["cross"][adj,-4:].sum(0)*14).astype(int).tolist(),
      changed_vs_cross={k:int(np.sum((w>p)!=(pred["cross"]>p))) for k,w in pred.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

