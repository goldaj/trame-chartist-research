"""D1-687: split a price phrase at minimum cross-level link density."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.rotationshelter_d1 import gather
from research.token_grammar.wickchoir import read,summary
PROTOCOL="f736dace2aafbc61a916dcb455881aac4ede3782"
def normalize(x):
    z=np.log(x);o=z.min(1,keepdims=True);d=z.max(1,keepdims=True)-o
    return np.round(np.divide(z-o,d,out=np.zeros_like(z),where=d>1e-14),12)
def graph(z):
    return abs(z[:,:,None]-z[:,None,:])<=.25+1e-12
def measures(z,g,moving=True):
    k=np.arange(4,13)
    d=np.column_stack([g[:,:j,j:].mean((1,2)) for j in k])
    r=np.column_stack([z[:,j:].mean(1)-z[:,:j].mean(1) for j in k])
    i=(d.shape[1]-1-np.argmin(d[:,::-1],axis=1)) if moving else np.full(len(z),4)
    t=np.arange(len(z))
    return np.c_[k[i]/16,d[t,i],r[t,i]]
def fields(x):
    z=normalize(x);g=graph(z)
    i,j=np.triu_indices(16,1)
    f=np.c_[z[:,-1]-z[:,0],np.sign(z[:,-1,None]-z[:,:-1]).mean(1),g[:,i,j].mean(1),z.mean(1)]
    b=np.c_[np.roll(z[:,:-1],3,axis=1),z[:,-1]]
    return dict(cross=np.c_[f,measures(z,g)],fixed=np.c_[f,measures(z,g,False)],rotated=np.c_[f,measures(b,graph(b))],margins=f)
def check():
    a=np.r_[np.zeros(9),np.ones(7)][None,:];b=a.copy();b[:,:-1]=np.roll(b[:,:-1],3,axis=1)
    assert measures(a,graph(a))[0,0]==9/16 and measures(a,graph(a))[0,1]==0
    assert measures(b,graph(b))[0,1]>0
    x=np.exp(a)
    for k in fields(x):np.testing.assert_equal(fields(x)[k],fields(x*8)[k])
    assert measures(np.zeros_like(a),graph(np.zeros_like(a)))[0,0]==12/16
    t=np.arange(80)*tr.H1;x=np.arange(80)+10;o=t[[55]]-2*tr.H1
    f,a=gather(t,x,o,16);x[54:]*=10;g,b=gather(t,x,o,16)
    assert a.all() and b.all();np.testing.assert_equal(f,g)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    x,ok=gather(ht,hx[:,3],end,16);fs=fields(x)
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
      noncentral=float(np.mean(fs["cross"][adj,4]!=.5)),
      mean_density={k:float(v[adj,5].mean()) for k,v in fs.items() if k!="margins"},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


