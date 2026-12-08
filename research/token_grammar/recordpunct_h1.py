"""H1-547: irreversible punctuation on a double record."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="68d3605847c925b9e51aa7c2e37dae682edf00b2"
def parse(t,b,w,fixed=False):
    a=[];last=None;previous=None;out={}
    for k,x,r in zip(t,b,w):
        if previous is not None and k-previous!=tr.H1:a=[];last=None
        previous=k
        n=len(a)+1
        is_record=n>=4 and r>max(y[1] for y in a) and abs(x)>max(abs(y[0]) for y in a)
        a.append((x,r))
        if n==8 or (is_record and not fixed):
            last=(n/8,int(is_record),sum(z[0] for z in a)/n)
            a=[]
        if last is not None:
            out[k]=(*last,len(a)/8,(sum(z[0] for z in a)/len(a)) if a else 0.)
    return out
def window(t,x,o):
    wants=o[:,None]-np.arange(15,-1,-1)*tr.H1
    j=np.minimum(np.searchsorted(t,wants),len(t)-1)
    z=x[j];a=z[:,:,0];w=z[:,:,1];d=np.maximum(w.mean(1),1e-14)
    return np.c_[a.mean(1),a[:,-1],w[:,-1]/d],(t[j]==wants).all(1)
def check():
    t=np.arange(12)*tr.H1;a=np.arange(1,13)/12
    b=a.copy();b[:4]=b[[3,1,2,0]]
    p=parse(t,a,a)
    assert t[3] in p and t[3] not in parse(t,b,b)
    assert p[t[3]]==parse(t[:5],a[:5],a[:5])[t[3]]
    tg=t.copy();tg[5:]+=tr.H1*2
    assert tg[5] not in parse(tg,a,a)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    z=ht>=int(np.datetime64("2016-12-01","s").astype("int64"));ht=ht[z];hx=hx[z]
    v=np.log(hx[:,:4]);w=np.round(v[:,1]-v[:,2],12);r=np.round(v[:,3]-v[:,0],12)
    b=np.divide(r,w,out=np.zeros_like(r),where=w>0)
    dyn=parse(ht,b,w);fix=parse(ht,b,w,True);end=t-2*tr.H1
    m,ok=window(ht,np.c_[b,w],end)
    ok&=np.array([k in dyn and k in fix and k-tr.DAY in dyn for k in end])
    nil=(0,)*5
    z=np.array([dyn.get(k,nil) for k in end]);f=np.array([fix.get(k,nil) for k in end])
    u=np.array([dyn.get(k-tr.DAY,nil) for k in end])
    obs=dict(cross=np.c_[m,z],fixed=np.c_[m,f],lag=np.c_[m,u],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      differing_word_vs_fixed=int((z[adj]!=f[adj]).any(1).sum()),
      record_latest=int((z[adj,1]>0).sum()),opened=int((z[adj,3]>0).sum()),
      decisions_vs_fixed=int(((pred["cross"]>p)!=(pred["fixed"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
