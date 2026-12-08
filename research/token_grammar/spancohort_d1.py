from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="5bb75cf4ad2d5e2eb133c8b6d5a0fcf941946409"
from itertools import combinations
def glyph(g):
    u,v=np.triu_indices(4,1)
    chains=np.stack([g[:,i,j]&g[:,j,k] for i,j,k in combinations(range(4),3)],axis=1)
    return np.c_[g[:,u,v].mean(1),g[:,v,u].mean(1),chains.mean(1)]
def encode(a):
    s=a.reshape(-1,4,4,4)
    h=s[:,:,:,1].max(2);l=s[:,:,:,2].min(2);c=np.median(s[:,:,:,3],axis=2)
    g=(c[:,None,:]>=l[:,:,None])&(c[:,None,:]<=h[:,:,None])&~np.eye(4,dtype=bool)[None,:,:]
    d=h.max(1)-l.min(1);m=np.c_[d,(a[:,-1,3]-a[:,0,3])/np.where(d>0,d,1),
          g.sum(axis=(1,2))/12,(g&g.transpose(0,2,1)).sum(axis=(1,2))/12]
    p=[0,2,1,3]
    return m,glyph(g),glyph(g[:,p][:,:,p])
def fixture():
    g=np.zeros((1,4,4),bool);g[0,[0,1,2],[1,2,3]]=True
    p=[0,2,1,3];w=g[:,p][:,:,p]
    assert g.sum()==w.sum() and glyph(g)[0,2]>glyph(w)[0,2]
def check():
    fixture()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(encode(f),encode(y))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w=encode(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      any_chain=int((z[adj,2]>0).sum()),changed_chain=int((z[adj,2]!=w[adj,2]).sum()),
      differing_word_vs_rotate=int((z[adj]!=w[adj]).any(1).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
