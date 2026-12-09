"""D1-705: balance TRAIN by novelty of already observed words."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.rotationshelter_d1 import gather
PROTOCOL="5ed9e12c6b2b5d5ceaef537a90f46d40230da290"

def fields(a):
    s=np.log(a.reshape(-1,4,6,5)[:,:,:,:4])
    o,h,l,c=s.transpose(3,0,1,2)
    spread=(h-l).sum(2)
    b=c-o
    absb=abs(b).sum(2)
    d=np.divide(c[:,:,-1]-o[:,:,0],absb,out=np.zeros_like(absb),where=absb>1e-14)
    d=np.clip(d,-1.,1.)
    w=np.divide(spread-absb,spread,out=np.zeros_like(spread),where=spread>1e-14)
    x=np.stack((d,w),2).reshape(-1,8)
    word=np.stack((np.digitize(d,[-1./3,1./3]),(w>=.5).astype(int)),2).reshape(-1,8)
    return x,word

def novelty(words):
    return (words[:,1:]!=words[:,:1]).mean(2).min(1)

def predict(x,q,y,train,ev,w):
    a=x[train]
    mu=a.mean(0);sd=np.maximum(1.,a.std(0))
    u=(a-mu)/sd
    w=w/w.sum()
    f=np.linalg.solve(u.T@(u*w[:,None])+.1*np.eye(u.shape[1]),u.T@((y[train]-q[train])*w))
    return np.clip(q[ev]+.5*((x[ev]-mu)/sd)@f,0,1)

def check():
    w=np.zeros((2,8,8),int)
    w[1,0]=1
    np.testing.assert_equal(novelty(w),[0,1])
    ts=np.arange(100)*tr.H1
    o=ts[[80]]; v=np.full((100,5),10.)
    a,ok=gather(ts,v,o,24);v[81:]*=2
    b,g=gather(ts,v,o,24)
    assert ok.all() and g.all()
    np.testing.assert_equal(fields(a),fields(b))

def run(out):
    check(); root=Path("."); folder=root/"input"
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(root,38)
    t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    end=t-tr.DAY
    xs=[];ws=[];oks=[]
    for j in range(8):
        a,b=gather(ht,hx,end-j*tr.DAY,24)
        x,w=fields(a);xs.append(x);ws.append(w);oks.append(b)
    ok=np.all(oks,axis=0);x=xs[0]; n=novelty(np.stack(ws,axis=1))
    w=.5+2*n
    pred={k:q.copy() for k in ("base","cross","rotate","uniform")}
    mo=tr.month(t);adj=np.zeros(len(t),bool);eff=[]
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        ww=w[train];adj|=ev
        eff.append(float(ww.sum()**2/(ww@ww)/len(ww)))
        for k,r in (("cross",ww),("rotate",np.roll(ww,31)),("uniform",np.ones(len(ww)))):
            pred[k][ev]=predict(x,q,y,train,ev,r)
        np.testing.assert_allclose(pred["uniform"][ev],tr.fit(x,q,y,train,ev),atol=1e-13)
        assert t[train].max()<t[ev].min()
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      novelty_quantiles=np.quantile(n[ok],[0,.25,.5,.75,1]).tolist(),
      coefficients_effective_sample_range=[min(eff),max(eff)],
      repairs_harms={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()},
      changed_vs_cross={k:int(np.sum((v>p)!=(pred["cross"]>p))) for k,v in pred.items()},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)

if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
