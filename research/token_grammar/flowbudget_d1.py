"""D1-607: signed external flow budget stops."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
from research.s3r_exotic.binance_flows import load_flows,window
PROTOCOL="7971f7748aa93c6794446787265b7f88fb7a73da"
def pack(f,b,lim,fixed=False):
    v=0.;body=0;cl=[]
    for i,(x,y) in enumerate(zip(f,b)):
        v+=float(x);body+=int(y)
        stop=((i+1)%6==0) if fixed else abs(v)>=lim-1e-12
        if stop:
            cl.append((i,int(np.sign(np.round(v,12))),int(np.sign(body))));v=0.;body=0
    return [len(cl)/24,sum(x for _,x,_ in cl)/24,
            sum(x*y for _,x,y in cl)/max(1,len(cl)),(len(f)-1-cl[-1][0])/24 if cl else 1.,
            cl[-1][1] if cl else 0]
def take(t,x,end):
    want=end[:,None]-np.arange(23,-1,-1)*tr.H1
    j=np.minimum(np.searchsorted(t,want),len(t)-1)
    return np.log(x[j,:4]),(t[j]==want).all(1)
def flows(t,tape):
    v,ok=window(t,tape,72);v=v[:,::-1,:]
    vol,buy,_,_=v.transpose(2,0,1)
    return np.divide(2*buy-vol,vol,out=np.zeros_like(vol),where=vol>0),ok&(vol>0).all(1)
def lim(x):
    m=np.median(abs(x),axis=1)
    return m,np.maximum(.025,3*m)
def check():
    a=[.4,.4,-.4,-.4];b=[.4,-.4,.4,-.4];z=[1,1,-1,-1]
    assert sorted(a)==sorted(b) and pack(a,z,.75)[0]>.0 and pack(b,z,.75)[0]==0
    t=np.arange(100)*tr.H1;raw=np.tile([10.,14.,8.,12.,1.],(100,1));end=t[[80]]
    f,a=take(t,raw,end);z=raw.copy();z[81:,:4]*=10;g,b=take(t,z,end)
    assert a.all() and b.all();np.testing.assert_equal(f,g)
    fixture={i*tr.H1:(4.,3.,1.,1.) for i in range(100)}
    f,a=flows(end,fixture)
    for k in list(fixture):
        if k>end[0]:fixture[k]=(4.,0.,1.,-1.)
    g,b=flows(end,fixture)
    assert a.all() and b.all();np.testing.assert_equal(f,g)
    g[:,48:]=-3;np.testing.assert_equal(lim(f[:,24:48]),lim(g[:,24:48]))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1;x,ok=take(ht,hx,end);b=word(x)[:,0]
    op,hi,lo,cl=x.transpose(2,0,1);amp=np.maximum(hi-lo,0.)
    ratio=np.divide(cl-op,amp,out=np.zeros_like(op),where=amp>0)
    tape,pins,invalid=load_flows(Path("crossvenue02"));f,good=flows(end,tape);ok&=good
    now=f[:,48:];old=f[:,24:48];m,nn=lim(old);_,pn=lim(f[:,:24])
    margins=np.c_[now.mean(1),abs(now).mean(1),b.mean(1),abs(ratio).mean(1)]
    labs={k:np.array([pack(v,w,s,fix) for v,w,s in zip(h,b,z)]) for k,(h,z,fix) in 
          dict(cross=(now,nn,False),fixed=(now,nn,True),uniform=(np.sign(now)*m[:,None],nn,False),lag=(old,pn,False)).items()}
    fs={k:np.c_[margins,q0] for k,q0 in labs.items()};fs["margins"]=margins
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
      binance_checksums=pins,invalid=invalid,with_cut=int(((labs["cross"][:,0]>0)&adj).sum()),
      differences={k:int(np.any(v[adj]!=labs["cross"][adj],axis=1).sum()) for k,v in labs.items() if k!="cross"},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},
      changed_from_cross={k:int(((w>p)!=(pred["cross"]>p)).sum()) for k,w in pred.items() if k!="cross"},pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
