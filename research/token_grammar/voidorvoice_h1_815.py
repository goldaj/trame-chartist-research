"""H1-815: flat candles with trades are not empty minutes."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.wickchoir import read,summary
PROTOCOL="9994f42be2f6ca30d443ce992d3df8d68e2f5fae"
def pack(s,v,mode):
    n,w=s.shape;chosen=np.zeros(n,bool);age=np.zeros(n,int);tag=np.zeros(n)
    out=np.zeros((n,5))
    for j in range(w):
        rising=s[:,j]!=0
        if mode=="fixed":
            ok=np.full(n,j==w//2)
        else:
            ok=(~chosen)&rising&(age>=2)
        if ok.any():
            out[ok]=np.c_[np.full(n,(j+1)/w),age/w,s[:,j],tag,np.ones(n)][ok]
            chosen|=ok
        age=np.where(rising,0,age+1)
        tag=np.where(rising,0,np.maximum(tag,v[:,j]))
    out[~chosen,1]=age[~chosen]/w
    return out,chosen
def check():
    s=np.array([[0,0,1,-1],[0,0,1,-1]])
    v=np.array([[1,0,1,1],[0,0,1,1]],bool)
    x,k=pack(s,v,"real")
    assert k.all() and x[:,3].tolist()==[1,0]
    np.testing.assert_array_equal(x[0,[0,1,2,4]],x[1,[0,1,2,4]])
    s[:,-1]=0;v[:,-1]=0
    np.testing.assert_array_equal(x,pack(s,v,"real")[0])
def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[ht>=stamp("2013-01-01")]
    old,ok=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    x,m=gather(mt,np.log(mx[:,3]),ts-3*tr.H1,60,60)
    vv,o=gather(mt,mx[:,4],ts-3*tr.H1,60,59);v=vv>0
    s=np.sign(np.round(np.diff(x,axis=1),12))
    iso,closed=pack(s,v,"real");p0,_=pack(s,np.zeros_like(v),"no_volume")
    perm,_=pack(s,np.roll(v,17,axis=1),"perm")
    fixed,_=pack(s,v,"fixed")
    mat=dict(full=iso,price=p0,rotated=perm,fixed=fixed)
    joint=m&o&ok&v.any(1)
    embargo=stamp("2017-01-01")-20*tr.H1
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&joint
    rich=(ts<embargo)&joint
    adj=joint[ii];pp={"base":q.copy()}
    assert rich.sum()>short.sum()>10000 and adj.any()
    for name,qx in mat.items():
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            pp[k]=q.copy();pp[k][adj]=np.clip(q[adj]+.5*fit(qx,yy,train,ii[adj]),0,1)
    pp["cross"]=pp.pop("full_long")
    target=ii[adj];cl=closed[target]
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),closed=int(cl.sum()),volume_plateau=int(((iso[target,3]>0)&cl).sum()),
      volume_tag_changed_by_rotation=int((iso[target,3]!=perm[target,3]).sum()),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
