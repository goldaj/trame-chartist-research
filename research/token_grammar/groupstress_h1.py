"""One fixed loss-based group reweight, on the frozen LEXICALGAPS representation."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.lexicalgaps_h1 import encode,check as check_source
from research.token_grammar.recallbalance_h1 import matched
from research.token_grammar.wickchoir import read,summary
PROTOCOL="38ab23f2b7e11dd33630d20a488b9511d3e79142"
def weights(l,n):
    s=np.exp(40*(l-max(l)));s/=s.sum()
    i=np.argsort(l,kind="stable");r=s.copy();r[i]=s[i[::-1]]
    return s/n,r/n
def decode(x,y,q,a,b,g):
    v=matched(x,q,y,a,a,np.full(a.sum(),1/a.sum()))
    ix=g[a];n=np.bincount(ix,minlength=4)
    if not n.all(): return None
    l=np.bincount(ix,weights=(v-y[a])**2,minlength=4)/n
    f,r=weights(l,n)
    k=matched(x,q,y,a,b,np.full(a.sum(),1/a.sum()))
    np.testing.assert_allclose(k,tr.fit(x,q,y,a,b),atol=1e-14,rtol=0.)
    return dict(cross=matched(x,q,y,a,b,f[ix]),easy=matched(x,q,y,a,b,r[ix]),
       groupuniform=matched(x,q,y,a,b,.25/n[ix]),uniform=k),l,f*n
def check():
    check_source();l=np.array([.21,.25,.23,.27]);w,r=weights(l,np.ones(4))
    assert np.argmax(w)==3 and np.argmax(r)==0
    x=np.arange(100,dtype=float)[:,None]/100;y=np.arange(100)%2; q=np.full(100,.53)
    a=np.arange(100)<80;g=(np.arange(100)//2)%4
    f,l,w=decode(x,y,q,a,~a,g);y[~a]=1-y[~a]
    s,u,t=decode(x,y,q,a,~a,g)
    np.testing.assert_equal(l,u);np.testing.assert_equal(w,t)
    for k in f:np.testing.assert_equal(f[k],s[k])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1)
    spread=(x[:,:,1]-x[:,:,2]).mean(1);body=x[:,-1,3]>x[:,-1,0];m,f,_=encode(x);z=np.c_[m,f]
    pred={k:q.copy() for k in ("base","cross","easy","groupuniform","uniform")}
    adj=np.zeros(len(t),bool);mo=tr.month(t);group=np.full(len(t),-1);masses=[]
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==month)
        if train.sum()<720 or not ev.any(): continue
        grp=2*(spread>np.median(spread[train]))+body
        ans=decode(z,y,q,train,ev,grp)
        if ans is None:continue
        probs,l,w=ans;adj|=ev;group[ev]=grp[ev];masses.append(w)
        for k,v in probs.items():pred[k][ev]=v
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    diag={}
    for k,prediction in pred.items():
        diag[k]=[float(((prediction[group==i]-y[group==i])**2).mean()) for i in range(4)]
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      group_counts=np.bincount(group[adj],minlength=4).tolist(),train_softmax_median=np.median(masses,axis=0).tolist(),
      brier_by_group=diag,brier_worst={k:max(v) for k,v in diag.items()},
      changed_vs_uniform=int(((pred["cross"]>p)!=(pred["uniform"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
