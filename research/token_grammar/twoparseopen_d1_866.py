"""D1-866 live state of TWOPARSE without waiting for closure."""
import json,sys
from itertools import combinations
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.token_grammar.twoparse_d1_865 import score
def front(code):
    n,w=code.shape
    live=np.zeros((n,2,w+1),bool);live[:,:,0]=True
    out=[]
    for j,c in enumerate(code.T,1):
        p=np.stack([c,-c],1)
        pos=np.zeros_like(live);pos[:,:,1:]=live[:,:,:-1]
        neg=np.zeros_like(live);neg[:,:,:-1]=live[:,:,1:]
        nxt=(pos&(p>=0)[:,:,None])|(neg&(p<=0)[:,:,None])|(live&(p==0)[:,:,None])
        nxt[:,:,0]=False;live=nxt
        v=live[:,:,1:]
        out.append(np.stack([v.sum(2),np.argmax(v,2)+1,v.any(2)],2))
        out[-1][:,:,1]*=out[-1][:,:,2]
    return np.stack(out,1)

def features(code):
    f=front(code)
    a=np.concatenate([f[:,-1].reshape(len(code),-1)/8,f[:,:,0,0].mean(1,keepdims=True)/8,
                       f[:,:,1,0].mean(1,keepdims=True)/8],1)
    h=np.column_stack([np.ones(len(code)),code.mean(1),(code==0).mean(1),code[:,0],code[:,-1]])
    seen=f[:,:,:,2].any((1,2))
    both=f[:,:,:,2].all(2).sum(1)/8
    return h,a,both,f[:,-1,:,2].any(1)

def make_days(t,p,end):
    ds=t[t%tr.DAY==0]
    ii=np.minimum(np.searchsorted(t,ds[:,None]+3600*np.arange(24)),len(t)-1)
    ix=np.minimum(np.searchsorted(ds,end[:,None]-tr.DAY*np.arange(8,0,-1)),len(ds)-1)
    g=(t[ii]==ds[:,None]+3600*np.arange(24)).all(1)&np.isfinite(p[ii]).all((1,2))
    op=p[ii[:,0],0][ix];cl=p[ii[:,-1],3][ix]
    ok=g[ix].all(1)&(ds[ix]==end[:,None]-tr.DAY*np.arange(8,0,-1)).all(1)&(op>0).all(1)&(cl>0).all(1)
    r=np.divide(cl,op,out=np.ones_like(cl),where=op>0)
    code=np.where(r>np.exp(.004),1,np.where(r<np.exp(-.004),-1,0))
    h,f,both,alive=features(code)
    _,perm,pc,_=features(code[:,[0,2,4,6,1,3,5,7]])
    dual,_,_=score(code)
    return ({"front":np.column_stack([h,f,both]),"hist":h,
       "permuted":np.column_stack([h,perm,pc]),"gated":np.column_stack([h[:,0]*alive,h[:,1:],f,both])},
       ok, dict(alive=alive,both=both,closure=dual>0))

def check():
    from itertools import product
    rows=np.array(list(product((-1,0,1),repeat=5)))
    f=front(rows)
    for i,word in enumerate(rows):
        for k in range(1,6):
            pre=word[:k]
            for j,s in enumerate((1,-1)):
                opts=[(-1,0,1) if c==0 else (s*c,) for c in pre]
                vals={int(v[-1]) for v in map(np.cumsum,product(*opts)) if min(v)>0}
                assert list(f[i,k-1,j])==[len(vals),min(vals,default=0),int(bool(vals))]
    assert np.array_equal(f,front(np.c_[rows,np.ones(len(rows),int)])[:,:5])

def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,extra=make_days(ht,hx,ts-2*tr.DAY);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.DAY;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=int(mon.sum())
        for label,train in (("long",long),("short",short)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(parser_support={k:int(np.count_nonzero(v[ii]&ok[ii])) if v.dtype==bool else int(np.count_nonzero((v[ii]>0)&ok[ii])) for k,v in extra.items()},h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
