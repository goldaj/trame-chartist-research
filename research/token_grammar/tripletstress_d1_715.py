"""D1-715: couple alternation and amplitude stresses."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.rotationshelter_d1 import gather
PROTOCOL="0edb28850f4a4cbad5a09ffde6e85832fc982a6c"
def mark(v,r):
    a,b,c=v[:,:,:-2],v[:,:,1:-1],v[:,:,2:]
    alt=(a==c)&(a==-b)&(a!=0)
    stress=(r[:,:,1:-1]>r[:,:,:-2])&(r[:,:,1:-1]>r[:,:,2:])
    return alt,stress,b
def stats(v,m):
    n=m.sum(2)
    s=np.divide((v*m).sum(2),n,out=np.zeros(n.shape,float),where=n>0)
    return np.c_[n/4,s]
def parse(v,r):
    a,s,z=mark(v,r)
    base=stats(z,a)
    data={k:np.c_[base,stats(z,m)] for k,m in dict(cross=a&s,rotated=a&np.roll(s,2,axis=2),stress=s).items()}
    data["margins"]=base
    return data,a,s
def channels(x):
    l=np.log(x.reshape(-1,4,6,5)[:,:,:,:4])
    return np.sign(np.round(l[:,:,:,3]-l[:,:,:,0],12)),np.round(l[:,:,:,1]-l[:,:,:,2],12)
def check():
    v=np.array([[[1,-1,1,1,-1,1]],[[-1,1,-1,1,1,-1]]])
    r=np.array([[[1,4,2,1,1,1]],[[1,4,2,1,1,1]]])
    a,s,b=mark(v,r)
    assert (a&s).sum()==2 and b[0,0,0]==-b[1,0,0]
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(len(t),1));o=t[[80]]
    a,ok=gather(t,x,o,24);x[81:,:4]*=10
    b,g=gather(t,x*9,o,24)
    assert ok.all() and g.all()
    np.testing.assert_equal(channels(a),channels(b))
def run(out):
    check();root=Path(".");folder=root/"input"
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(root,38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=gather(ht,hx,t-tr.DAY,24)
    obs,al,st=parse(*channels(a))
    pred={k:q.copy() for k in ("base",*obs)};mo=tr.month(t);adj=np.zeros(len(t),bool)
    for h in np.unique(mo):
        start=int(h.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==h)
        if train.sum()<90 or not ev.any():continue
        assert t[train].max()<t[ev].min()
        adj|=ev
        for k,r in obs.items():pred[k][ev]=tr.fit(r,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      compound_tokens=int(((al&st)[ok]).sum()),alternate_tokens=int(al[ok].sum()),total_triplets=int(al[ok].size),
      days_with_compound=int(np.any((al&st)[ok],axis=(1,2)).sum()),
      repairs_harms={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()},
      changed_vs_cross={k:int(np.sum((v>p)!=(pred["cross"]>p))) for k,v in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
