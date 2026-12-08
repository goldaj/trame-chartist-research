"""H1-549: sparse decoder for causal punctuation."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="e7c9939d24c62344f337fae685664b17612941a4"
from research.token_grammar.recordpunct_h1 import parse,window,check as check_record
GROUPS=((0,1,2),(3,4,5),(6,7))
SHUFFLED=((0,3,6),(1,4,7),(2,5))
def proximal(u,r,groups,pen=.004):
    k=u.T@u/len(r)+.1*np.eye(u.shape[1]);g=u.T@r/len(r)
    step=1/np.linalg.eigvalsh(k)[-1]
    z=np.zeros(len(g))
    for _ in range(80):
        w=z-step*(k@z-g)
        for group in groups:
            j=list(group);n=np.linalg.norm(w[j]);w[j]*=max(0,1-step*pen*np.sqrt(len(j))/n) if n else 0
        z=w
    assert .5*z@k@z-g@z+pen*sum(np.sqrt(len(j))*np.linalg.norm(z[list(j)]) for j in groups)<=1e-14
    return z
def fit(x,q,y,trn,ev,groups):
    a=x[trn];mu=a.mean(0);sd=np.maximum(1.,a.std(0))
    u=(a-mu)/sd;v=(x[ev]-mu)/sd
    z=proximal(u,y[trn]-q[trn],groups)
    return np.clip(q[ev]+.5*(v@z),0,1),sum(np.linalg.norm(z[list(j)])>1e-14 for j in groups)
def check():
    check_record();u=np.eye(8);y=np.arange(8.)
    assert not proximal(u,y*0,GROUPS).any()
    np.testing.assert_allclose(proximal(u,y,GROUPS,0),(y/8)/(.1+1/8),atol=1e-12)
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
    z=np.array([dyn.get(k,nil) for k in end]);x=np.c_[m,z]
    pred={k:q.copy() for k in ("base","cross","shuffled","ridge")};adj=np.zeros(len(t),bool);mo=tr.month(t);active=[]
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        pred["ridge"][ev]=tr.fit(x,q,y,train,ev)
        pred["cross"][ev],a=fit(x,q,y,train,ev,GROUPS)
        pred["shuffled"][ev],b=fit(x,q,y,train,ev,SHUFFLED)
        active.append([int(a),int(b)])

    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      active_groups_per_fold=active,
      decisions_vs_ridge=int(((pred["cross"]>p)!=(pred["ridge"]>p)).sum()),
      decisions_vs_shuffled=int(((pred["cross"]>p)!=(pred["shuffled"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
