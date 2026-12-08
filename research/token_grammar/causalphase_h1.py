"""H1-522: lock the musical phase from pre-word volume."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="d2d6e228f259270a77f676adc8ea0d3add476c7a"
def get(t,x,o):
    wanted=o[:,None]-np.arange(23,-1,-1)*tr.H1
    i=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    ok=(t[i]==wanted).all(1);a=x[i]
    r=np.round(np.log(a[:,:,3]/a[:,:,0]),12)
    return r,a[:,:,4],ok
def launch(r,v):
    return v[:,:9].argmax(1)-9,abs(r[:,:9]).argmax(1)-9
def phases(r,i):
    a,b=[(np.arange(15)[None,:]-i[:,None])%k==0 for k in (3,5)]
    assert (a.sum(1)==5).all() and (b.sum(1)==3).all() and ((a&b).sum(1)==1).all()
    x=(a*r).sum(1)/5;y=(b*r).sum(1)/3
    return np.c_[x,y,x*y]
def semantic(r,v,j):
    i,b=launch(r,v);s=np.sign(r[:,9:]);m=np.c_[s.mean(1),s[:,-1],np.sign(r[:,:9]).mean(1)]
    return m,phases(s,i),phases(s,j),phases(s,np.zeros(len(r),int)),phases(s,b),i
def check():
    r=np.zeros((1,24));v=np.zeros_like(r);r[0,9::3]=1
    v[0,0]=2;assert semantic(r,v,np.array([0]))[1][0,0]==1
    w=v.copy();w[0,1]=3;assert semantic(r,w,np.array([0]))[1][0,0]==0
    v[:,9:]=40;assert launch(r,v)[0][0]==-9
    t=np.arange(80)*tr.H1;q=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    x,v,a=get(t,q,o-tr.H1);q[55:,3]=9;y,w,b=get(t,q,o-tr.H1)
    assert a.all() and b.all();np.testing.assert_equal((x,v),(y,w))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=get(ht,hx,t-2*tr.H1);u,w,k=get(ht,hx,t-26*tr.H1)
    ok&=k;j,_=launch(u,w);m,z,lag,fix,b,i=semantic(r,v,j)
    obs=dict(cross=np.c_[m,z],lag=np.c_[m,lag],fixed=np.c_[m,fix],absolute_body=np.c_[m,b],margins=m)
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
      phase_histogram=np.bincount(i[adj]+9,minlength=9).tolist(),
      phase_change_vs_lag=int((i[adj]!=j[adj]).sum()),different_words_vs_lag=int(np.any(z[adj]!=lag[adj],axis=1).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
