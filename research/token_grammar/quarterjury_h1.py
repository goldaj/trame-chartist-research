"""H1-668: compare median and mean corrections across historical quarters."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.antipode_d1 import word,BASE,N,check as check_word
PROTOCOL="80e9fe828b7138a6d0e6d1b1e835d96921e26636"
def pack(sums,counts):
    valid=counts>=8;num=valid.sum(0);strength=sums/(1+counts)
    med=np.array([np.median(strength[valid[:,i],i]) if num[i]>=4 else 0 for i in range(len(num))])
    equal=np.where(num>=4,(strength*valid).sum(0)/np.maximum(1,num),0)
    w=counts*valid
    weighted=np.where(num>=4,(strength*w).sum(0)/np.maximum(1,w.sum(0)),0)
    return med,equal,weighted,num
def check():
    check_word();counts=np.array([[9],[9],[9],[90]])
    sums=np.array([[.1],[.1],[.1],[-.2]])*(1+counts)
    m,e,w,k=pack(sums,counts);assert m[0]>.09 and e[0]>.02 and w[0]<0 and k[0]==4
    m,e,w,k=pack(np.zeros((4,1)),counts);assert m[0]==e[0]==w[0]==0
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);s=word(x);ind=(s+1)@BASE
    pred={k:q.copy() for k in ("base","exact","ridge","cross","equal","weighted")};adj=np.zeros(len(t),bool)
    mo=tr.month(t);quarter=(tr.month(t-tr.H1).astype(int))//3
    qs,idx=np.unique(quarter,return_inverse=True)
    ends=((qs+1)*3).astype("datetime64[M]").astype("datetime64[s]").astype(int)
    eligible=np.zeros(len(t),bool);votes=np.zeros(len(t),int)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int));cut=start-20*tr.H1
        train=ok&(t<cut);ev=ok&(mo==month)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        mask=train&(ends[idx]<cut)
        count=np.bincount(idx[mask]*N+ind[mask],minlength=len(qs)*N).reshape(-1,N)
        total=np.bincount(idx[mask]*N+ind[mask],weights=(y-q)[mask],minlength=len(qs)*N).reshape(-1,N)
        m,e,w,num=pack(total,count);i=ind[ev];votes[ev]=num[i]
        eligible[ev]=num[i]>=4
        for k,r in (("cross",m),("equal",e),("weighted",w)):pred[k][ev]=np.clip(q[ev]+.5*r[i],0,1)
        n_all=np.bincount(ind[train],minlength=N)
        s_all=np.bincount(ind[train],weights=(y-q)[train],minlength=N)
        pred["exact"][ev]=np.clip(q[ev]+.5*s_all[i]/(1+n_all[i]),0,1)
        pred["ridge"][ev]=tr.fit(s,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    assert all(np.array_equal(pred[k][~eligible],q[~eligible]) for k in ("cross","equal","weighted"))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      quarters_eligible_windows=int(eligible.sum()),
      partially_observed_windows=int((adj&(votes>0)&~eligible).sum()),
      vote_counts=dict(zip(map(str,np.unique(votes[adj])),map(int,np.unique(votes[adj],return_counts=True)[1]))),
      changed_vs_equal=int(((pred["cross"]>p)!=(pred["equal"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
