"""H1-944: transfer BITGAIN to hour-long letters."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.trame_parallel.valid_bitgain_table import table,fast
from research.token_grammar.bitgain_d1_857 import payload as exact_payload

PROTOCOL='9215049461d1dc76ca3604705194f4b8b8ef45e3b247260e49d043e98870aaca'

def features(code,cuts):
    out=np.zeros((len(code),8))
    hit=np.flatnonzero(cuts)
    if not len(hit):
        return out
    r=code[hit]; k=cuts[hit]; n=len(hit); row=np.arange(n)
    counts=np.ones((n,2)); trans=np.ones((n,2,2))
    prev=np.full(n,-1); first=np.zeros(n); last=np.zeros(n)
    gain=np.zeros(n); pos=np.zeros(n); switches=np.zeros(n); total=np.zeros(n)
    for i in range(r.shape[1]):
        active=(i<k)&(r[:,i]!=0); j=(r[:,i]>0).astype(int); old=np.maximum(0,prev)
        P=counts[row,j]/counts.sum(1)
        Q=np.where(prev<0,.5,trans[row,old,j]/trans[row,old].sum(1))
        gain+=np.where(active,np.log2(Q/P),0)
        counts[row,j]+=active
        trans[row,old,j]+=active&(prev>=0)
        switches+=active&(prev>=0)&(prev!=j)
        first=np.where(active&(prev<0),r[:,i],first); last=np.where(active,r[:,i],last)
        prev=np.where(active,j,prev);pos+=active&(j==1);total+=active
    out[hit]=np.column_stack([np.ones(n),k/12,gain,first,last,pos/np.maximum(1,total),
                               switches/np.maximum(1,total-1),1-total/k])
    return out

def check(look):
    rng=np.random.default_rng(20261210)
    r=rng.integers(-1,2,(192,12))
    r[0]=(1,-1)*6
    k=fast(r,look)
    assert k[0]==6 and int(fast(r[:1,:6],look)[0])==k[0]
    for i in range(len(r)):
        j=i%12+1
        z=features(r[i:i+1],np.array([j]))[0]
        np.testing.assert_allclose(z,exact_payload(r[i,:j],False),atol=2e-14)
    v=features(r[:1],k[:1])
    r[0,6:]=0
    np.testing.assert_array_equal(v,features(r[:1],fast(r[:1],look)))

def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,8)) for k in ("full","fixed","duration","permuted")}
    ok=np.zeros(n,bool);look=table();check(look)
    assert sha256(look.tobytes()).hexdigest()=="86d44a1cd07f59d26dc8f39aec6f03f13c7f13da8b2d63c56535d87194dd3298"
    for a in range(0,n,2048):
        s=slice(a,a+2048)
        times=end[s,None]-tr.H1*np.arange(11,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1);z=x[ix]
        ok[s]=(t[ix]==times).all(1)&np.isfinite(z).all((1,2))
        r=np.sign(np.nan_to_num(z[:,:,3]-z[:,:,0])).astype(np.int8)
        mat["full"][s]=features(r,fast(r,look))
        mat["fixed"][s]=features(r,np.full(len(r),12))
        mat["duration"][s,:2]=mat["full"][s,:2]
        q=r[:,[0,2,4,6,8,10,1,3,5,7,9,11]]
        mat["permuted"][s]=features(q,fast(q,look))
    return mat,ok

def run(out):
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-3*tr.H1
    mat,complete=make(ht,hx,end)
    ok=oo&complete
    embargo=stamp("2017-01-01")-20*tr.H1
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&ok
    rich=(ts<embargo)&ok
    adj=ok[ii];pp={"base":q.copy()}
    assert rich.sum()>short.sum()>15000 and adj.any()
    for name,qx in mat.items():
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            closed=qx[:,0]>0;c=closed[ii]&adj
            pp[k]=q.copy()
            if c.any() and (train&closed).sum()>=40:pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,train&closed,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    desc={}
    for name,qx in mat.items():
        v=qx[ii[adj]]; hit=v[:,0]>0
        desc[name]=dict(closed=int(hit.sum()),median_hours=float(np.median(v[hit,1])*12) if hit.any() else None,
                        
                        train_closed_short=int((short&(qx[:,0]>0)).sum()),
                        train_closed_long=int((rich&(qx[:,0]>0)).sum()))
    primary=adj&(mat["full"][ii,0]>0)
    overlap=primary&(mat["fixed"][ii,0]>0)
    sub=lambda keep: summary(t[keep],y[keep],p[keep],{k:v[keep] for k,v in pp.items()}) if keep.sum()>=40 and np.unique(y[keep]).size==2 else None
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,
      shared_closed=sub(overlap),n_shared=int(overlap.sum()),primary_closed=sub(primary),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    correct=(pp["cross"]>p)==y; refok=(q>p)==y
    result["decision_changes"]={"repairs":int((correct&~refok).sum()),"degradations":int((~correct&refok).sum())}
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
