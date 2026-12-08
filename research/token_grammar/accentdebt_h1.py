"""H1-680: causal debt to an anticipated accent."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="1eb87e1302d07fb5e72663884bfb3abf96deebb3"
def stream(t,z):
    n=len(t);e=np.zeros((n,3),int);classified=np.zeros((n,3),bool);open_=np.zeros((n,3));age=np.full(n,8)
    prev=None;last=None;a=b=None
    for i,(h,w) in enumerate(zip(t,z)):
        if prev is not None and h-prev!=tr.H1:last=a=b=None
        prev=h
        if w and last is not None:
            gap=i-last
            for j,g in enumerate((a,4,b)):
                if g is not None:
                    e[i,j]=np.sign(gap-g);classified[i,j]=True
            a,b=min(gap,8),a
        if w:last=i
        if last is None:continue
        age[i]=min(i-last,8)
        for j,g in enumerate((a,4,b)):
            if g is not None:open_[i,j]=min(max(i-last-g,0),8)/8
    return e,classified,open_,age
def check():
    t=np.arange(20)*tr.H1;z=np.zeros(20,int);z[[0,2,6,7]]=1
    e,m,s,a=stream(t,z)
    assert e[6,0]==1 and e[7,0]==-1 and s[5,0]==1/8
    assert e[6,1]==0 and not m[6,2] and e[7,2]==-1
    z[12:]=1
    for x,y in zip((e,m,s,a),stream(t,z)):np.testing.assert_equal(x[:12],y[:12])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);keep=(ht>int(np.datetime64("2012-01-01","s").astype(int)))&(ht<tr.END)
    ht=ht[keep];op,hi,lo,cl=np.log(hx[keep,:4]).T
    b=np.round(cl-op,12); span=np.round(hi-lo,12)
    z=np.where(abs(b)>.55*span,np.sign(b),0).astype(int)
    ix=np.searchsorted(ht,t-2*tr.H1);assert np.array_equal(ht[ix],t-2*tr.H1)
    j=ix[:,None]-np.arange(15,-1,-1)
    ok=(ht[j]==ht[ix,None]-np.arange(15,-1,-1)*tr.H1).all(1);w=z[j]
    e,m,opn,age=stream(ht,z)
    f=np.c_[abs(w).mean(1),w.mean(1),abs(w[:,-4:]).mean(1),w[:,-4:].mean(1),age[ix]/8]
    names=("cross","fixed","older");fs=dict(margins=f);bits={}
    for k,name in enumerate(names):
        u,v=e[j,k],m[j,k];loc=np.max(np.where(v,np.arange(16),-1),axis=1)
        pos=np.arange(len(t));s=np.where(loc>=0,u[pos,loc],0)
        sf=s*w[pos,loc]
        fs[name]=np.c_[f,*(((u==x)&v).mean(1) for x in (-1,0,1)),s,sf,opn[ix,k]]
        bits[name]=dict(classified=int(m[:,k].sum()),late=int(((e[:,k]==1)&m[:,k]).sum()),
                        overdue_origins=int((opn[ix,k]>0).sum()))
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);te=ok&(mo==month)
        if train.sum()<720 or not te.any(): continue
        adj|=te
        for kn,v in fs.items():pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      categorized_full_stream=bits,changed_vs_fixed=int(((pred["cross"]>p)!=(pred["fixed"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
