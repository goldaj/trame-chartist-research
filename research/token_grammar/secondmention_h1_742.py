"""H1-742: close a phrase when a typed pair is mentioned twice."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="6ae63d70e0aaf2af22c1d26806cfda14ae6bc15e"
def emit(w):
    code=((w[:,0]+1)*3+w[:,1]+1).astype(int)
    close=np.zeros_like(code,dtype=bool);mask=np.zeros(len(w),np.int16)
    n=np.zeros(len(w),np.int8)
    for i,c in enumerate(code.T):
        bit=1<<c;n+=1
        e=((mask&bit)!=0)|(n==8)
        close[:,i]=e
        mask=np.where(e,0,mask|bit);n=np.where(e,0,n)
    return close
def summarize(w,c):
    words=np.concatenate((w,abs(w)),axis=1).transpose(0,2,1)
    tot=np.zeros((len(w),4));stem=tot.copy()
    n=np.zeros(len(w),int);closed=c.sum(1)
    for i in range(w.shape[2]):
        e=c[:,i];n+=1;stem+=words[:,i]
        tot+=np.where(e[:,None],stem/n[:,None],0)
        stem[e]=0;n[e]=0
    return np.c_[closed/16,n/16,tot/np.maximum(closed,1)[:,None],stem[:,:2]/np.maximum(n,1)[:,None]]
def fields(x,p):
    w=word(x);g=w.reshape(-1,2,4,4)
    m=np.c_[g.mean(3).reshape(-1,8),abs(g).mean(3).reshape(-1,8)]
    cuts=dict(cross=emit(w),prior_mask=emit(word(p)),
              fixed=np.broadcast_to(np.arange(16)%4==3,(len(x),16)))
    return {k:np.c_[m,summarize(w,c)] for k,c in cuts.items()},cuts
def check():
    w=np.array([[[1,1,-1,-1],[0,0,0,0]],[[1,-1,1,-1],[0,0,0,0]]])
    a=emit(w);np.testing.assert_equal(a,[[0,1,0,1],[0,0,1,0]])
    np.testing.assert_equal(emit(w[:,:,:2]),a[:,:2])
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(100,1))
    o=t[[60]]-2*tr.H1;f,g=source(t,x,o);p,h=source(t,x,o-24*tr.H1)
    x[59:,:4]*=10;ff,gg=source(t,x,o);pp,hh=source(t,x,o-24*tr.H1)
    assert g.all() and h.all() and gg.all() and hh.all()
    a,_=fields(f,p);b,_=fields(ff,pp)
    for k in a:np.testing.assert_equal(a[k],b[k])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,ok=source(ht,hx,end);prev,old=source(ht,hx,end-24*tr.H1);ok&=old;fs,cuts=fields(x,prev)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==m)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
            closure_histogram={k:v[adj].sum(0).tolist() for k,v in cuts.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

