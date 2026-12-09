"""D1-775: earlier nested votes require two-unit confirmed openings."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="540461059c56367c42aa47da40d766aff4ef28b6"
from research.token_grammar.nesteddebt_d1_774 import votes

def brackets(x,thr):
    w=x.shape[-1]
    k=np.arange(w); level=x.cumsum(-1)
    mask=abs(level)>=thr
    opened=np.where(mask.any(-1),mask.argmax(-1),w)
    sg=np.sign(np.take_along_axis(level,np.minimum(opened,w-1)[...,None],axis=-1)[...,0])
    back=(level==0)&(k>opened[...,None])
    close=np.where(back.any(-1),back.argmax(-1),w)
    return opened,close,sg


def token(p,v,step,threshold,allow):
    n,w,k=p.shape
    a,b,pa=brackets(p,threshold);c,d,pv=brackets(v,threshold)
    closed=(b<k)&(d<k)
    lead=a<=c if allow else a<c
    hit=closed&lead&(c<d)&(d<b)
    j=hit.argmax(1);use=hit.any(1);r=np.arange(n)
    out=np.c_[use,(j*30+(b[r,j]+1)*step)/1440,
             pa[r,j],pv[r,j],(d[r,j]-c[r,j])/np.maximum(b[r,j]-a[r,j],1)]
    out[~use]=0
    return out,closed.sum(1),(closed&(a==c)).sum(1)


def check():
    p=np.array([[[1,1,1,1,-1,-1,-1,-1]]])
    v=np.array([[[1,-1,1,1,-1,-1,0,0]]])
    a=token(p,v,1,2,False)[0]
    assert a[0,0]==1 and a[0,1]==8/1440
    assert not token(p,v,1,1,False)[0].any()
    assert token(p,v,1,1,True)[0].any()
    assert not token(p[:,:,:-1],v[:,:,:-1],1,2,False)[0].any()
    p=np.concatenate([p,np.ones((1,1,1))],axis=2)
    v=np.concatenate([v,-np.ones((1,1,1))],axis=2)
    np.testing.assert_array_equal(a,token(p,v,1,2,False)[0])


def forms(ts,x,end):
    modes={"full":(1,2,False),"coarse":(5,2,False),"joint1":(1,1,True),"joint2":(1,2,True),"original":(1,1,False)}
    hits={k:np.zeros((len(end),5)) for k in modes}
    closes={k:np.zeros((len(end),2),dtype=int) for k in modes}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(1469,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix]
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(x0).all((1,2))
        minute=votes(x0,1);coarse=votes(x0,5)
        for k,(step,z,allow) in modes.items():
            f,n,t=token(*(minute if step==1 else coarse),step,z,allow)
            hits[k][s]=f;closes[k][s]=np.c_[n,t]
    return hits,valid,closes

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-2*tr.DAY
    a,v,cl=forms(mt,mx,end)
    good=oo&v
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    mat=a
    for name,qx in mat.items():
        sel=ii[adj];closed=qx[sel,0]>0
        counts[name]=int(closed.sum());age[name]=float(1440*np.mean(qx[sel,1][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            pp[k]=q.copy()
            if eligible.any() and c.any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,mean_close_minutes=age,closure_ties={k:v[ii[adj]].sum(0).tolist() for k,v in cl.items()},
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
