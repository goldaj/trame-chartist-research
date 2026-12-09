"""D1-650: dictionary transfer H2→H8; disjoint model-fit origins."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="a09d31beb384ce95e98e1740e50de9aae2fdd763"
def arrays(x):
    j=np.arange(13)[:,None]+np.arange(3)[None,:]
    return np.swapaxes(x[:,:,j],1,2).transpose(0,1,3,2),x[:,0,3:]
def design(a):
    flat=a.reshape(*a.shape[:-2],-1)
    return np.concatenate([np.ones((*flat.shape[:-1],1)),flat],axis=-1)
def soft(x):
    p=np.exp(x-x.max(axis=-1,keepdims=True))
    return p/p.sum(axis=-1,keepdims=True)
def learn(a,b,train):
    x=design(a[train,:9]).reshape(-1,1+a.shape[-2]*a.shape[-1]);y=(b[train,:9]+1).ravel()
    target=np.eye(3)[y];w=np.zeros((x.shape[1],3));penalty=np.full((x.shape[1],1),.05);penalty[0]=0
    for _ in range(60):
        w-=.2*(x.T@(soft(x@w)-target)/len(x)+penalty*w)
    return w
def aggregate(x,width):
    a=x.reshape(-1,16,width,4)
    return np.stack([a[:,:,0,0],a[:,:,:,1].max(2),a[:,:,:,2].min(2),a[:,:,-1,3]],axis=2)
def paired(t,x,end):
    parts=[source(t,x,end-16*k*tr.H1) for k in range(7,-1,-1)]
    a=np.concatenate([v for v,k in parts],axis=1)
    return aggregate(a[:,-32:],2),aggregate(a,8),np.logical_and.reduce([k for v,k in parts])
def transfer(a,b,c,d,train):
    u=c[:,-4:];w=learn(a,b,train);flip=u.copy();flip[...,1]*=-1
    unigram=np.bincount((d[train,:9]+1).ravel(),minlength=3)+1
    return dict(cross=soft(design(u)@w),flipped=soft(design(flip)@w),
        native=soft(design(u)@learn(c,d,train)),
        unigram=np.broadcast_to(unigram/unigram.sum(),d[:,-4:].shape+(3,)))
def check():
    z=np.ones((4,2,16),dtype=int);z[:,0]=np.arange(16)%3-1;z[:,1]=0
    a,b=arrays(z);np.testing.assert_equal(a[0,0,:,0],[-1,0,1])
    train=np.array([True,True,False,False])
    p=transfer(a,b,a,b,train)["cross"];assert np.all(p.argmax(axis=-1)-1==b[:,-4:])
    y=z.copy();y[~train]*=-1;y[train,:,12:]*=-1
    aa,bb=arrays(y);np.testing.assert_equal(learn(a,b,train),learn(aa,bb,train))
    t=np.arange(200)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(200,1))
    o=t[[150]]-2*tr.H1;f,g,a=paired(t,x,o);y=x.copy();y[149:,:4]*=10;ff,gg,b=paired(t,y,o)
    assert a.all() and b.all();np.testing.assert_equal(f,ff);np.testing.assert_equal(g,gg)
    z=np.tile([0.,1.,-1.,.5],(1,32,1));z[:,1]=[.5,2.,-.3,1.]
    np.testing.assert_equal(aggregate(z,2)[0,0],[0.,2.,-1.,1.])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);i,j,ok=paired(ht,hx,t-tr.DAY-2*tr.H1);x=word(j);b,z=x.transpose(1,0,2)
    m=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            z.mean(1),abs(z).mean(1),z[:,-4:].mean(1),abs(z[:,-4:]).mean(1)]
    a,b=arrays(word(i).astype(int));c,d=arrays(x.astype(int));yaux=d[:,-4:]
    keys=("cross","flipped","native","unigram","margins")
    acc={k:[0.,0,0] for k in keys if k!="margins"}
    pred={k:q.copy() for k in ("base",*keys)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for mth in np.unique(mo):
        start=int(mth.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==mth)
        if train.sum()<180 or not ev.any():continue
        history=np.flatnonzero(train)[-365:];cut=len(history)//2
        lex=np.zeros(len(t),bool);lex[history[:cut]]=True
        train[:]=False;train[history[cut:]]=True
        assert t[lex].max()<t[train].min()<=t[train].max()<t[ev].min()
        sel=lex|train|ev;te=train[sel];ee=ev[sel];ya=yaux[sel]
        adj|=ev
        pred["margins"][ev]=tr.fit(m,q,y,train,ev)
        for k,v in transfer(a[sel],b[sel],c[sel],d[sel],lex[sel]).items():
            certainty=v.max(axis=2);expectation=v[:,:,2]-v[:,:,0]
            bits=-np.log2(np.take_along_axis(v,(ya+1)[...,None],axis=2)[...,0])
            pred[k][ev]=tr.fit(np.c_[m[sel],bits.mean(1),(bits*ya).mean(1),expectation.mean(1),certainty.mean(1)],q[sel],y[sel],te,ee)
            u=acc[k];u[0]+=float(bits[ee].sum());u[1]+=int((v[ee].argmax(axis=2)-1==ya[ee]).sum());u[2]+=int(bits[ee].size)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      auxiliary_next_body={k:dict(bits=v[0]/v[2],accuracy=v[1]/v[2],suffix_symbols=v[2]) for k,v in acc.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},
      changed_from_cross={k:int(((w>p)!=(pred["cross"]>p)).sum()) for k,w in pred.items() if k!="cross"},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
