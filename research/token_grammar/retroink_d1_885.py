"""D1-885: retrograde references between causally sealed LZ78 phrases."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.trame_parallel.valid_midnight_marker import check_midnight

from itertools import product
PROTOCOL="D1-885-retroink"

def parse(word):
    vocab={};frag=();out=np.zeros((4,4))
    for j,k in enumerate(word,1):
        frag+=(int(k),)
        if frag in vocab:
            continue
        l=len(frag)
        rev=frag[::-1]; neg=tuple(-x for x in frag); old=vocab.get(rev,0)
        hits=(l>=2 and old>0, l>=2 and neg in vocab, l>=2, l>=2 and rev==frag)
        for i,yes in enumerate(hits):
            if yes and out[i,0]==0:
                last=vocab.get(neg,0) if i==1 else old if i==0 else j-l
                out[i]=[j/24.,l/24.,sum(frag)/l,(j-last)/24.]
        vocab[frag]=j;frag=()
    return out, len(vocab),len(frag)

def check():
    check_midnight(1577836800)
    seen=set()
    for x in product((-1,0,1),repeat=7):
        a,n,op=parse(x)
        if a[0,0]>0:
            stop=round(24*a[0,0])
            assert not parse(x[:stop-1])[0][0,0]
            np.testing.assert_array_equal(parse(x[:stop])[0][0],a[0])
            np.testing.assert_array_equal(parse(x+(1,))[0][0],a[0])
            seen.add(tuple(a[:,0]>0))
    assert seen and any(not b[1] for b in seen)
    assert not parse([1]*9)[0][0,0]

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(23,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    o,h,l,c=np.log(np.where(np.isfinite(p[:,:,:4])&(p[:,:,:4]>0),p[:,:,:4],1.0)).transpose(2,0,1)
    body=c-o
    parsed=[parse(row) for row in np.sign(np.round(body,12)).astype(int)]
    f=np.stack([x[0] for x in parsed]); counts=np.array([x[1:] for x in parsed])/24.
    den=np.maximum(abs(body).sum(1),1e-12)
    common=np.c_[np.ones(len(end)),np.tanh(body.sum(1)/.1),np.tanh(abs(body).sum(1)/.1),
                 body.sum(1)/den,np.sign(body).mean(1),counts]
    variants={k:np.c_[common,f[:,i,:]] for i,k in enumerate(("front","negate","any","palindrome"))}
    variants["simple"]=np.c_[common,np.zeros_like(f[:,0,:])]
    return variants,ok,f[:,0,0]>0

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
    mat,complete,active=make(ht,hx,ts-2*tr.DAY);ok=oo&complete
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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},pivot_days=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
