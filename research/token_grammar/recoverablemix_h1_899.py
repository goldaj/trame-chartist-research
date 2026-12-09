"""H1-899: independent typed grammar slots and reversible multi-scale fields."""
import json,sys
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr, affineseam_h1_884 as af, projectivehinge_h1_888 as pr
from research.token_grammar import typecapture_h1_886 as ty, diamondseal_h1_891 as di
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="a24ca0f075677db00d9e7dd7b085895bff3d2c61"
NAMES=("affine","projective","capture","diamond")
WIDTH=(5,6,6,6)
SIGNCOL=(2,2,2,3)

def interactions(left,right):
    out=[]
    for i,j in combinations(range(4),2):
        a,b=left[i],right[j]
        e=a[:,0]*b[:,0]
        out.extend((e,e*(a[:,1]-b[:,1]),e*a[:,SIGNCOL[i]]*b[:,SIGNCOL[j]]))
    return np.column_stack(out)


def tested_fields(t,x,end):
    n=len(end); mat=[np.zeros((n,w)) for w in WIDTH]
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        when=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,when),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==when).all(1)
        mat[0][s]=af.glyph(*af.fields(z,1)[:2],1,"typed")
        mat[1][s]=pr.glyph(*pr.fields(z,1),1,"full")
        mat[2][s]=ty.glyph(*ty.fields(z,1),1,"full")
        mat[3][s]=di.glyph(*di.fields(z,1),1,"full")
    return mat,ok


def coarse(t,x,end):
    grid=end[:,None]-tr.H1*np.arange(23,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1)
    ok=(t[ix]==grid).all(1)
    z=x[ix]
    o,h,l,c,v=z[:,-1].T
    r=h-l
    body=np.divide(c-o,r,out=np.zeros_like(r),where=(r>0)&(v>0))
    wick=np.divide(np.minimum(o,c)-l-(h-np.maximum(o,c)),r,out=np.zeros_like(r),where=(r>0)&(v>0))
    r=z[:,:,1].max(1)-z[:,:,2].min(1)
    daily=np.divide(c-z[:,0,0],r,out=np.zeros_like(r),where=r>0)
    vol=np.sign(v[:,None]-z[:,:-1,4]).mean(1)
    return np.c_[body,wick,daily,vol],ok


def run(out):
    af.check();pr.check();ty.check();di.check()
    root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[ht>=stamp("2013-01-01")]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-3*tr.H1
    z,ok=tested_fields(mt,mx,end)
    native,nok=coarse(ht,hx,end)
    old_ix=np.minimum(np.searchsorted(ts,ts-tr.DAY),len(ts)-1)
    keep=oo&ok&nok&(ts[old_ix]==ts-tr.DAY)&ok[old_ix]
    native_pack=np.column_stack(z)
    pieces=np.split(native_pack,np.cumsum(WIDTH)[:-1],axis=1)
    for a,b in zip(z,pieces):np.testing.assert_array_equal(a,b)
    small=np.c_[native_pack,native]
    assert small.shape[1]==27
    rich=np.c_[small,interactions(z,z)]
    shifted=np.c_[small,interactions(z,[a[old_ix] for a in z])]
    twin=np.tile(small/np.sqrt(2),2)
    assert rich.shape[1]==45 and np.isfinite(rich).all()
    mats=dict(zip(NAMES,z));mats.update(minute=native_pack,coarse=native,scales=small,rich=rich,shifted=shifted,duplicate=twin)
    emb=stamp("2017-01-01")-20*tr.H1
    ln=keep&(ts<emb);sn=ln&(ts>=stamp("2015-01-01"))
    adj=keep[ii];ev=ii[adj]
    assert ln.sum()>34000 and sn.sum()>17000 and adj.sum()>43000
    pp={"base":q.copy()};aliases={}
    for name,val in mats.items():
        for label,s in (("long",ln),("short",sn)):
            k=name+"_"+label
            outp=q.copy();outp[adj]=np.clip(q[adj]+.5*fit(val,yy,s,ev),0,1)
            pp["cross" if k=="rich_long" else k]=outp
    for v in ("long","short"):
        a=pp["duplicate_"+v];b=pp["scales_"+v]
        aliases[v]=float(np.max(abs(a-b)))
        assert aliases[v]<1e-12
        np.testing.assert_array_equal(a>p,b>p)
    qty=np.column_stack([a[ev,0] for a in z]).sum(1).astype(int)
    obj=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),reference_sha256=base,
      minute_pins=pins,h1_sha256=tr.SOURCE,short_train=int(sn.sum()),long_train=int(ln.sum()),
      coverage=int(adj.sum()),emission_counts=np.bincount(qty,minlength=5).tolist(),duplication_max_error=aliases,
      pooled=summary(t,y,p,pp),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,support=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
