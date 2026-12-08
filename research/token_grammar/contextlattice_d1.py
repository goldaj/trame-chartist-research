"""D1-624: older daily rank picks the suffix scale."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="26c6859ad2a543055d402fb4d2f4dc50cec86d26"
def days(ht,hx,origin):
    end=origin[:,None,None]-tr.DAY*np.arange(5,0,-1)[None,:,None]
    want=end-tr.H1*np.arange(23,-1,-1)[None,None,:]
    j=np.minimum(np.searchsorted(ht,want),len(ht)-1)
    r=np.round(np.log(hx[j[:,:,-1],3]/hx[j[:,:,0],0]),12)
    return r,(ht[j]==want).all(axis=(1,2))
def rank(r):
    a=abs(r);end=a[:,-1:]
    return (a<end).sum(1)+((a==end).sum(1)+1)/2
def choose(rank):
    return np.where(rank>=4,0,np.where(rank>=2,1,2))
def spec(x):
    return np.stack([np.c_[x[:,:,-n:].mean(2),abs(x[:,:,-n:]).mean(2)] for n in (4,8,16)],1)
def check():
    r=np.array([[0,1,2,3,4],[1,1,2,4,1],[1,2,3,4,0]])
    np.testing.assert_equal(rank(r),[5,2,1]);np.testing.assert_equal(choose(rank(r)),[0,1,2])
    t=np.arange(200)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(200,1))
    o=np.array([7*tr.DAY]);f,a=days(t,x,o);g=x.copy();g[t>o[0]-tr.DAY]*=10;h,b=days(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(f,h)
    assert not days(np.delete(t,110),np.delete(x,110,axis=0),o)[1][0]
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);origin=t-tr.DAY
    assert (origin%tr.DAY==0).all()
    i,ok=source(ht,hx,origin-2*tr.H1);r,known=days(ht,hx,origin);ok&=known
    x=spec(word(i));z=rank(r);s=choose(z);rr=np.arange(len(t));altern=(origin//tr.DAY)%3
    m=np.c_[x[:,0],x[:,2],np.sign(r[:,-1]),z/5]
    fs=dict(cross=np.c_[m,x[rr,s]],fixed=np.c_[m,x[:,1]],reverse=np.c_[m,x[rr,2-s]],
            alternating=np.c_[m,x[rr,altern]],margins=m)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      width={k:v.shape[1] for k,v in fs.items()},
      choices={k:np.bincount(v[adj],minlength=3).tolist() for k,v in
            dict(adapt=s,reverse=2-s,alternating=altern).items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},
      changed_from_cross={k:int(((w>p)!=(pred["cross"]>p)).sum()) for k,w in pred.items() if k!="cross"},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
