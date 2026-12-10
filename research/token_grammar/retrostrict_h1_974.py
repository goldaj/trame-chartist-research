"""H1-974 hourly transfer of RETROINK, with truly retrograde reference."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.token_grammar.retroink_d1_885 import parse
PROTOCOL="H1-974-local-freeze"

def strict(word):
    vocab={};frag=()
    for j,k in enumerate(word,1):
        frag+=(int(k),)
        if frag in vocab:
            continue
        r=frag[::-1]; neg=tuple(-x for x in frag); old=vocab.get(r,0)
        if len(frag)>=2 and old and r!=neg:
            return np.array([j/24.,len(frag)/24.,sum(frag)/len(frag),(j-old)/24.])
        vocab[frag]=j;frag=()
    return np.zeros(4)

def check():
    x=[-1,-1,0,0,0,-1]
    a=strict(x)
    assert a[0]==6/24 and a[1]==2/24 and not strict(x[:-1]).any()
    np.testing.assert_array_equal(a,strict(x+[1,0,1]))
    assert not strict([-1,1,-1,1,-1,1,-1,1]).any()

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(23,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    o,h,l,c=np.log(np.where(np.isfinite(p[:,:,:4])&(p[:,:,:4]>0),p[:,:,:4],1.0)).transpose(2,0,1)
    body=c-o;word=np.sign(np.round(body,12)).astype(int)
    a=[parse(row) for row in word]; f=np.stack([x[0] for x in a])
    stats=np.array([x[1:] for x in a])/24.
    den=np.maximum(abs(body).sum(1),1e-12)
    common=np.c_[np.ones(len(end)),np.tanh(body.sum(1)/.1),np.tanh(abs(body).sum(1)/.1),
                 body.sum(1)/den,np.sign(body).mean(1),stats]
    s=np.stack([strict(row) for row in word])
    return dict(front=np.c_[common,s],retro=np.c_[common,f[:,0,:]],negate=np.c_[common,f[:,1,:]],
         novel=np.c_[common,f[:,2,:]],simple=np.c_[common,np.zeros_like(s)]),ok,s[:,0]>0

def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[ht>=stamp("2013-01-01")]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(ht,hx,ts-3*tr.H1);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.H1;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
