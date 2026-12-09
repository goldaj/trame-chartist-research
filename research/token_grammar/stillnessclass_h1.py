"""H1-786: distinguish flat candles by observed volume."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.volumeplacement_h1_744 import window
from research.token_grammar.wickchoir import read,summary


PROTOCOL="e497c280a896cf36f0c3836ca3bbbd69511bea19"
def rotate(flat,quiet):
    out=np.zeros_like(quiet);rows=np.arange(len(flat))
    last=np.max(np.where(flat,np.arange(flat.shape[1]),0),axis=1)
    for i in range(flat.shape[1]):
        k=flat[:,i];out[k,i]=quiet[rows[k],last[k]];last[k]=i
    return out
def counts(test,flat,body):
    return np.c_[test.mean(1),np.cumprod(test[:,::-1],axis=1).mean(1),
        (test[:,:-1]*(~flat[:,1:])*body[:,1:]).sum(1)/flat.shape[1]]
def features(x):
    op,hi,lo,cl,v=x.transpose(2,0,1);flat=hi==lo;zero=flat&(v==0)
    body=np.sign(cl-op);span=np.log(hi.max(1)/lo.min(1));net=np.log(cl[:,-1]/op[:,0]);vol=v.sum(1)
    def div(a,b):return np.divide(a,b,out=np.zeros_like(a),where=b>0)
    base=np.c_[counts(flat,flat,body),div(net,span),div(v[:,-15:].sum(1),vol)]
    zz=rotate(flat,zero)
    return dict(cross=np.c_[base,counts(zero,flat,body),counts(flat&~zero,flat,body)],
                rotated=np.c_[base,counts(zz,flat,body),counts(flat&~zz,flat,body)],margins=base),zero,flat
def check():
    flat=np.array([[0,1,1,0,1,1]],bool);q=np.array([[0,1,0,0,0,1]],bool)
    z=rotate(flat,q);np.testing.assert_equal(z,[[0,1,1,0,0,0]])
    assert z.sum()==q.sum() and not (z&~flat).any()
    t=np.arange(100)*60;x=np.tile([10.,14.,8.,12.,1.],(100,1))
    o=t[[80]];a,g=window(t,x,o);x[81:,:4]*=10;b,gg=window(t,x,o)
    assert g.all() and gg.all()
    for k,v in features(a.reshape(-1,60,5))[0].items():
        np.testing.assert_equal(v,features(b.reshape(-1,60,5))[0][k])
def run(out):
    check();folder=Path("input");pins=tr.validate_minute_sources(folder,Path("input-manifest.json"))
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("M1",folder,60);z,ok=window(ht,hx,t-tr.H1-60)
    choices,zero,flat=features(z.reshape(-1,60,5));del z,hx
    pred={k:q.copy() for k in ("base",*choices)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        hist=np.flatnonzero(ok&(t<start-20*tr.H1))[-1440:];ev=ok&(mo==m)
        if len(hist)<720 or not ev.any():continue
        train=np.zeros(len(t),bool);train[hist]=True;adj|=ev
        assert t[train].max()<t[ev].min()
        for k,v in choices.items():pred[k][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      minute_manifest_sha256=sha256(Path('input-manifest.json').read_bytes()).hexdigest(),
      fraction_windows_with_zero_flat=float(np.mean(zero[adj].any(1))),
      fraction_windows_with_active_flat=float(np.mean((flat[adj]&~zero[adj]).any(1))),
      number_zero_flat=int(zero[adj].sum()), number_active_flat=int((flat[adj]&~zero[adj]).sum()),
      changed_vs_cross={k:int(np.sum((v>p)!=(pred['cross']>p))) for k,v in pred.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


