"""D1-537: close at the second nonzero sign change."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="63d9db71bea4f3ae5c0d0e1d0948844e59b1223f"
def parse(s):
    previous=turns=start=0
    closed=[]
    for i,cur in enumerate(s):
        if not cur:continue
        turns+=bool(previous and cur!=previous)
        previous=cur
        if turns==2:
            closed.append((i-start+1,cur))
            start=i+1;previous=turns=0
    return closed,len(s)-start
def fingerprint(length,s):
    if not len(length):return [0.,0.,0.]
    letters=s[np.cumsum(length)-1]
    return [letters.mean(),np.average(letters,weights=length),letters[-1]]
def encode(b):
    s=np.sign(np.round(b,12))
    out=[[],[],[],[]]
    for v in s:
        w,tail=parse(v);l=np.array([p[0] for p in w],int)
        f=fingerprint(l,v);g=fingerprint(np.roll(l,1),v)
        out[0].append([*((v.reshape(4,4).sum(1))/4),len(l)/5,tail/16])
        out[1].append(f);out[2].append(g);out[3].append(len(l))
    return tuple(np.array(x) for x in out)
def check():
    rng=np.random.default_rng(20261208)
    x=rng.choice((-1,1),(1024,16))
    m,z,w,r=encode(x)
    seen={};collision=False
    for a,b in zip(m,z):
        k=tuple(a)
        if k in seen and not np.array_equal(seen[k],b):
            collision=True;break
        seen[k]=b
    assert collision
    for row in x[:10]:
        events,_=parse(row)
        for k in range(17):
            shorter,_=parse(row[:k]);new,_=parse(np.r_[row[:k],-row[k:]])
            assert events[:len(shorter)]==shorter==new[:len(shorter)]
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]];f,a=source(t,x,o-2*tr.H1);x[54:,:4]*=10;g,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all()
    for i,j in zip(encode(f[:,:,3]-f[:,:,0]),encode(g[:,:,3]-g[:,:,0])):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    m,seq,shift,r=encode(x[:,:,3]-x[:,:,0])
    obs=dict(cross=np.c_[m,seq],rotate=np.c_[m,shift],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==month)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in obs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      origins_with_closures=int((r[adj]>0).sum()),closed=int(r[adj].sum()),censored=int((m[adj,-1]>0).sum()),
      changed_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
