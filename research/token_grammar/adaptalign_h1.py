"""H1-695: time-aware edit alignment for two variable-cut readings."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="0a549c56180a3b2ec61812fbefb28c4fbfd73dd4"
def scan(seq):
    last=0;z=0;a=0;c=[]
    for i,x in enumerate(seq):
        x=int(x);z+=x
        if x and x==last:
            c.append((i,int(np.sign(z)),i-a+1));last=z=0;a=i+1
        else:last=x
    return c
def margin(z):
    return [len(z)/8,sum(v for _,v,_ in z)/max(1,len(z)),z[-1][1] if z else 0,
            (15-z[-1][0])/16 if z else 1.,sum(d for _,_,d in z)/(16*max(1,len(z)))]
def align(a,b,timed=True):
    dp=[(2*j,0,0) for j in range(len(b)+1)]
    for i,(ea,x,_) in enumerate(a,1):
        curr=[(2*i,0,0)]
        for j,(eb,y,_) in enumerate(b,1):
            c,n,r=dp[j-1];near=abs(ea-eb)<=1 or not timed
            same=x==y
            align=(c+(0 if near else 1) if same else c+2,n-int(same and near),r-(x if same and near else 0))
            c,n,r=dp[j];remove=(c+2,n,r)
            c,n,r=curr[-1];insert=(c+2,n,r)
            curr.append(min(align,remove,insert))
        dp=curr
    c,n,r=dp[-1]
    return [c/16,-n/8,-r/8]
def fields(x):
    b,w=word(x).transpose(1,0,2)
    a=[scan(z) for z in b];c=[scan(z) for z in w]
    mm=np.array([margin(s)+margin(t) for s,t in zip(a,c)])
    rot=[sorted(((e+3)%16,s,d) for e,s,d in z) for z in c]
    fs={key:np.c_[mm,np.array([align(s,t,timed) for s,t in zip(a,channel)])] for key,(channel,timed) in
        dict(cross=(c,True),rotated=(rot,True),untimed=(c,False)).items()}
    fs["margins"]=mm
    return fs
def check():
    a=[(1,1,2),(4,-1,3)];b=[(2,1,3),(7,-1,5)]
    assert align(a,a)==[0.,.25,0.] and align(a,b)[0]==1/16 and align(a,b,False)[0]==0.
    seq=[1,1,-1,0,-1,-1,1,1]
    for k in range(len(seq)+1):assert scan(seq[:k])==[e for e in scan(seq) if e[0]<k]
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(fields(f),fields(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,ok=source(ht,hx,end);fs=fields(x)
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
      feature_rows_changed={k:int(np.any(v[adj,10:]!=fs["cross"][adj,10:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
