"""H1-654: causal attachment rules for rests between signed bodies."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="bb04b274caf93e106a31429631fcbf5e460ed2e9"
def parse(sym,kind):
    n,k=sym.shape
    last=np.zeros(n,int); active=last.copy(); pending=last.copy(); leading=last.copy(); dropped=last.copy()
    lengths=np.zeros((n,k),int); signs=lengths.copy(); closed=lengths.copy()
    for j,b in enumerate(sym.T):
        zero=b==0; known=last!=0
        leading+=zero&~known
        pending+=zero&known
        end=~zero&known&(last!=b);same=~zero&known&(last==b)
        assign=(kind!="drop")
        lengths[:,j]=np.where(end,active+(pending if kind=="left" else 0),0)
        signs[:,j]=np.where(end,last,0);closed[:,j]=end
        if not assign: dropped+=np.where(~zero,pending,0)
        active=np.where(end,1+(pending if kind=="right" else 0),
              np.where(same,active+1+(pending if assign else 0),np.where(~zero,1,active)))
        last=np.where(zero,last,b)
        pending=np.where(zero,pending,0)
        assert np.all(lengths[:,:j+1].sum(1)+active+pending+leading+dropped==j+1)
    return lengths,signs,closed,active,pending
def marks(out):
    length,sg,closed,u,p=out
    i=np.maximum(np.where(closed,np.arange(length.shape[1]),-1).max(1),0)
    return np.c_[length[np.arange(len(i)),i],(sg*length).sum(1),u]/length.shape[1]
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    body=np.round(cl-op,12); span=np.round(hi-lo,12)
    z=np.where(abs(body)>.1*span,np.sign(body),0).astype(int)
    a,l,d=(parse(z,k) for k in ("right","left","drop"));np.testing.assert_equal(a[2],l[2]);np.testing.assert_equal(a[2],d[2])
    m=np.c_[(z==1).mean(1),(z==-1).mean(1),body.sum(1)/np.maximum(abs(body).sum(1),1e-14),a[2].mean(1),a[4]/16]
    return m,marks(a),marks(l),marks(d),a[2]
def check():
    z=np.array([[1,0,0,-1],[1,0,0,1]])
    r,l,d=(parse(z,k) for k in ("right","left","drop"))
    assert [a[0][0,-1] for a in (r,l,d)]==[1,3,1]
    assert [a[3].tolist() for a in (r,l,d)]==[[3,4],[1,4],[1,2]]
    zz=np.c_[z,[-1,-1],[1,1],[0,0]]
    for k,out in zip(("right","left","drop"),(r,l,d)):
       for a,b in zip(parse(zz,k)[:3],out[:3]):np.testing.assert_equal(a[:,:4],b)
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);m,f,r,u,ends=encode(x)
    obs=dict(cross=np.c_[m,f],left=np.c_[m,r],margins=m,drop=np.c_[m,u])
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);te=ok&(mo==month)
        if train.sum()<720 or not te.any(): continue
        adj|=te
        for kn,v in obs.items():pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      closed=int(ends[adj].sum()),trailing_pending_rest=int((m[adj,-1]>0).sum()),
      different_words=int((f[adj]!=r[adj]).any(1).sum()),
      changed_vs_left=int(((pred["cross"]>p)!=(pred["left"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
