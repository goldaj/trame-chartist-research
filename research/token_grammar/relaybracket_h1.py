"""H1-783: close each two-voice inversion relay at most once."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word

PROTOCOL="7f176e0b1127963092ebf529d7deef2105c3f6bf"
def inverse(w):
    return np.where(w[:,:,:-1]*w[:,:,1:]==-1,w[:,:,1:],0)
def match(e):
    m=e.copy()
    n,_,h=m.shape
    c=np.zeros((n,3),int);s=c.copy()
    lag=np.zeros((n,2),int)
    for i in range(h):
        f=m[:,:,i]
        same=(f[:,0]!=0)&(f[:,0]==f[:,1])
        c[same,0]+=1;s[same,0]+=f[same,0]
        m[same,:,i]=0
        for now in range(2):
            first=1-now
            for d in range(1,min(3,i)+1):
                v=m[:,now,i]
                k=(v!=0)&(v==m[:,first,i-d])
                c[k,first+1]+=1;s[k,first+1]+=v[k];lag[k,first]+=d
                m[k,now,i]=0;m[k,first,i-d]=0
    open=m[:,:,-3:]
    return c,s,lag,np.abs(open).sum(2),open.sum(2)
def fields(w):
    e=inverse(w)
    base=np.c_[w.mean(2),abs(w).mean(2),abs(e).mean(2),e.mean(2)]
    def f(e,typed=True):
        c,s,lag,op,z=match(e)
        if not typed:
            c=np.c_[c[:,0],c[:,1:].sum(1)];s=np.c_[s[:,0],s[:,1:].sum(1)]
            lag=lag.sum(1,keepdims=True);op=op.sum(1,keepdims=True);z=z.sum(1,keepdims=True)
        return np.c_[base,c/15,s/15,lag/45,op/3,z/3]
    q=e.copy();q[:,1]=np.roll(e[:,1],5,axis=1)
    return dict(cross=f(e),anonymous=f(e,False),rotated=f(q),margins=base)
def check():
    e=np.zeros((1,2,15),int);e[0,0,[0,3,8,10,14]]=1;e[0,1,[3,4,11]]=1
    c,s,lag,op,z=match(e)
    np.testing.assert_equal(c,[[1,1,0]])
    np.testing.assert_equal(lag,[[1,0]])
    np.testing.assert_equal(op,[[1,0]])
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(100,1))
    o=t[[60]]-2*tr.H1;f,g=source(t,x,o);x[59:,:4]*=10;ff,gg=source(t,x,o)
    assert g.all() and gg.all()
    for k,v in fields(word(f)).items():np.testing.assert_equal(v,fields(word(ff))[k])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1)
    w=word(x).astype(int)
    choices=fields(w)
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
      counts_by_agreement_type=match(inverse(w[adj]))[0].sum(0).tolist(),
      windows_with_open_suffix=int(np.sum(match(inverse(w[adj]))[3].sum(1)>0)),
      changed_vs_cross={k:int(np.sum((v>p)!=(pred['cross']>p))) for k,v in pred.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


