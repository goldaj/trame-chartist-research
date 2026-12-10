"""D1-902: weighted dictionary where global tariff first beats local density."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="D1-902-preregistered"
from research.trame_parallel.valid_midnight_marker import check_midnight
W=10

from research.trame_parallel.valid_tariff_market import compare
from research.token_grammar.circlepivot_h1_987 import discretize

def feat(w,k,gap):
    if not k:return (0.,0.,0.,0.)
    q=w[5:5+k]
    return (k/5.,float(gap)/45.,(q.count('2')-q.count('0'))/k,q.count('1')/k)

def check():
    check_midnight(1577836800)
    assert compare("0000000000")[0]==(3,3) and compare("0000000000")[2]==(0,0)

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(W-1,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    body=np.log(np.where(np.isfinite(p[:,:,3])&(p[:,:,3]>0),p[:,:,3],1.))-np.log(np.where(np.isfinite(p[:,:,0])&(p[:,:,0]>0),p[:,:,0],1.))
    x=discretize(body,.0015)+1
    f=np.zeros((len(x),6,4))
    for j,row in enumerate(x):
        w=''.join(map(str,row))
        k0,g0=0,0
        for i,(k,g) in enumerate(compare(w)):
            f[j,i]=feat(w,k,g)
            if i==0:k0,g0=k,g
        if k0 and len(set(w[5:5+k0]))>1:f[j,3]=feat(w,k0,g0)
        if len(set(w[5:8]))==1:f[j,4]=feat(w,3,0)
    m=np.c_[np.ones(len(end)),np.tanh(body.sum(1)/.05),np.tanh(abs(body).sum(1)/.05),
            (x==0).mean(1),(x==2).mean(1),(x[:,:5]==1).mean(1),(x[:,5:]==1).mean(1)]
    duration=f[:,0].copy();duration[:,1:]=0
    return dict(front=np.c_[m,f[:,0]],reverse=np.c_[m,f[:,1]],fixed=np.c_[m,f[:,2]],hetero=np.c_[m,f[:,3]],homogeneous=np.c_[m,f[:,4]],duration=np.c_[m,duration],simple=np.c_[m,f[:,5]]),ok,f[:,0,0]>0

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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closure_train={k:[int((long&(v[:,-4]>0)).sum()),int((short&(v[:,-4]>0)).sum())] for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
