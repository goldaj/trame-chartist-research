"""D1-572: irrevocable inverse clauses with matched first-close controls."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="f843a1a3b2dfefcf5a135fc57c1c9c4e0ee81872"
def accept(a,b,mode):
    if np.count_nonzero(a)<2 or np.count_nonzero(b)<2:return False
    if mode=="inverse":return np.array_equal(a,-b[::-1])
    if mode=="direct":return np.array_equal(a,-b)
    return int(a.sum()+b.sum())==0
def parse(x,mode):
    start=0;events=[]
    for j in range(len(x)):
        l=j-start+1
        if l in (4,6,8):
            h=start+l//2
            if accept(x[start:h],x[h:j+1],mode):
                events.append((j,l,int(x[start])));start=j+1
            elif l==8:start+=1
    assert 0<=len(x)-start<8
    return events,len(x)-start
def pack(z,mode):
    s=[]
    for x in z:
        a,r=parse(x,mode);n=len(x)
        s.append([len(a)/n,(n-1-a[-1][0])/n if a else 1,
                  a[-1][1]*a[-1][2]/n if a else 0,r/n])
    return np.array(s)
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    b=np.round(cl-op,12); span=np.round(hi-lo,12)
    z=np.where(abs(b)>.1*span,np.sign(b),0).astype(int)
    m=np.c_[(z==1).mean(1),(z==-1).mean(1),z[:,-1],b.sum(1)/np.maximum(abs(b).sum(1),1e-14)]
    return m,*(pack(z,k) for k in ("inverse","direct","sum"))
def check():
    a=np.array([1,-1,1,-1]);b=np.array([1,-1,-1,1])
    c=np.array([1,0,-1,-1,1,0]);u=np.ones(8,int)
    assert np.array_equal(np.sort(a),np.sort(b))
    assert parse(a,"inverse")[0]==[(3,4,1)] and not parse(b,"inverse")[0]
    assert parse(b,"direct")[0]==[(3,4,1)] and not parse(a,"direct")[0]
    assert parse(c,"sum")[0]==[(5,6,1)] and not parse(c,"direct")[0] and not parse(c,"inverse")[0]
    assert parse(u,"inverse")==([],7)
    for k in ("inverse","direct","sum"):
        z=np.r_[a,b,c,u];long=parse(z,k)[0]
        for j in range(len(z)+1):
            t,r=parse(z[:j],k);assert t==[q for q in long if q[0]<j] and r<8
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-tr.H1;f,a=source(t,x,o);g=x.copy();g[55:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    m,seq,shift,reverse=encode(x)
    obs=dict(cross=np.c_[m,seq],rotate=np.c_[m,shift],margins=m,sumonly=np.c_[m,reverse])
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
      inverse_closed=int((seq[adj,0]>0).sum()),direct_closed=int((shift[adj,0]>0).sum()),
      sum_closed=int((reverse[adj,0]>0).sum()),
      different_words=int((seq[adj]!=shift[adj]).any(1).sum()),
      changed_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
