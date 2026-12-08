"""D1-562: elapsed duration of a completed clause selects the next threshold."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="0bccc73f9d2e1fd16df1dc382817a43d7673aa7f"
def parse(inputs,mode):
    n=len(inputs);run=np.zeros(n);age=np.zeros(n,int);bar=np.full(n,2.)
    nclose=np.zeros(n,int);end=np.zeros_like(inputs);lens=np.zeros_like(inputs,dtype=int)
    for i,v in enumerate(inputs.T):
        run+=v;age+=1
        e=np.abs(run)>=bar
        end[e,i]=np.sign(run[e]);lens[e,i]=age[e]
        nclose+=e
        if mode=="adaptive":bar[e]=np.where(age[e]<=2,3.,1.)
        if mode=="alternate":bar[e]=np.where(nclose[e]%2==1,3.,1.)
        run[e]=0;age[e]=0
    return end,lens,age,bar
def encode(x):
    b=np.round(x[:,:,3]-x[:,:,0],12);pre=b[:,:4];p=b[:,4:]
    base=np.maximum(abs(pre).mean(1),1e-8)
    r=p/base[:,None]
    m=np.c_[np.sign(pre).mean(1),p.sum(1)/np.maximum(abs(p).sum(1),1e-14),np.sign(p[:,-1])]
    def marks(z):
        d,l,age,bar=z
        return np.c_[(d!=0).mean(1),d.mean(1),age/12,bar/3]
    a=parse(r,"adaptive");v=parse(r,"alternate");f=parse(r,"fixed")
    return m,marks(a),marks(v),marks(f),a[1],v[1]
def check():
    x=np.array([[1.,1,1,1,1,.4,.4,.4,1,1,1,1]])
    a,l,_,_=parse(x,"adaptive");b,h,_,_=parse(x,"alternate")
    assert a[0,8]!=0 and b[0,8]==0 and l[0,7]==3 and h[0,7]==3
    x[:,9:]*=-10
    np.testing.assert_equal(a[:,:9],parse(x,"adaptive")[0][:,:9])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]];f,a=source(t,x,o-2*tr.H1);x[54:,:4]*=10;g,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    m,seq,shift,fixed,la,lb=encode(x)
    obs=dict(cross=np.c_[m,seq],rotate=np.c_[m,shift],margins=m,fixed=np.c_[m,fixed])
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==month)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in obs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      closed_length_counts={k:np.bincount(v[adj][v[adj]>0],minlength=13).tolist() for k,v in (("adaptive",la),("alternate",lb))},
      open_tail_count=int((seq[adj,2]>0).sum()),
      changed_vs_fixed=int(((pred['cross']>p)!=(pred['fixed']>p)).sum()),
      different_words=int((seq[adj]!=shift[adj]).any(1).sum()),
      changed_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
