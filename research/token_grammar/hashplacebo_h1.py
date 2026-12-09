"""H1-784: fixed low-hash-bit family as forecasting placebo."""
from hashlib import sha256
import csv,io,json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.blockprosody_h1 import design, PIN, H
from research.token_grammar.arrivalspan_h1 import parse, END
from research.token_grammar.wickchoir import read,summary


PROTOCOL="19fd1345abc96016390b758390dc9392fbe42a38"
def load():
    raw=Path("exotic393/private/tape.csv").read_bytes()
    assert sha256(raw).hexdigest()==PIN
    p,bad=parse(raw);assert len(p)==72693 and bad==0
    h=np.array(sorted(p));a=np.array([p[i] for i in h])
    low={}
    for i,block,ms in csv.reader(io.StringIO(raw.decode())):
        if i.isdecimal() and int(ms)<END and int(i) in p:
            k=int(i);assert p[k]==int(ms)
            low[k]=int(block[-2:],16)
    return h,a,np.array([low[k] for k in h])
def arms(o,h,a,low):
    source,ok,_=design(o,None,None,h,a)
    i=np.maximum(np.searchsorted(a,o*1000-H,side="right")-1,12)
    w=i[:,None]-np.arange(12,-1,-1)
    g=np.diff(a[w],axis=1);z=np.sign(g-np.median(g,axis=1)[:,None])
    v=low[w[:,1:]]
    fs={"margins":source["margins"]}
    for k in range(8):
        x=2*((v>>k)&1)-1
        f=np.c_[x.reshape(-1,2,6).mean(2),x[:,-1],(x*z).reshape(-1,2,6).mean(2)]
        fs["bit"+str(k)]=np.c_[source["margins"],f]
    return fs,ok
def check():
    h=np.arange(100,134);a=np.arange(8,42)*(H//4);low=np.arange(34)%256;o=np.array([9*tr.H1])
    f,g=arms(o,h,a,low);assert g.all()
    m,b=arms(o,np.r_[h,h[-1]+1],np.r_[a,a[-1]+H],np.r_[low,255]);assert b.all()
    for k in f:np.testing.assert_equal(f[k],m[k])
    assert f["bit0"][0,6] in (-1,1) and not np.array_equal(f["bit0"],f["bit7"])
def simultaneous(t,y,p,pred):
    month=tr.month(t);m=np.unique(month);g=np.stack([month==k for k in m]).astype(int)
    z=np.stack([pred[k]>p for k in pred],1).astype(int);up=y.astype(bool);dn=~up
    A=g[:,up]@z[up];B=g[:,dn]@(1-z[dn]);u=g[:,up].sum(1);d=g[:,dn].sum(1)
    actual=.5*(A.sum(0)/u.sum()+B.sum(0)/d.sum())
    rng=np.random.default_rng(784);idx=rng.integers(len(m),size=(2000,len(m)))
    b=.5*(A[idx].sum(1)/u[idx].sum(1,keepdims=True)+B[idx].sum(1)/d[idx].sum(1,keepdims=True))
    out={}
    for ctrl in ("margins","base"):
        j=list(pred).index(ctrl);diff=b-b[:,j,None]
        out[ctrl]={k:dict(delta=float(actual[i]-actual[j]),lower95=float(np.quantile(diff[:,i],.05)),
            lower_bonferroni=float(np.quantile(diff[:,i],.05/8))) for i,k in enumerate(pred) if k.startswith("bit")}
    return out
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    h,a,low=load();choices,ok=arms(t-tr.H1,h,a,low)
    pred={k:q.copy() for k in ("base",*choices)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        hist=np.flatnonzero(ok&(t<start-20*tr.H1));ev=ok&(mo==m)
        if len(hist)<720 or not ev.any():continue
        train=np.zeros(len(t),bool);train[hist]=True;adj|=ev
        assert t[train].max()<t[ev].min()
        for k,v in choices.items():pred[k][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      arrival_sha256=PIN, matched=simultaneous(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,{**pred,'cross':pred['bit0']}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


