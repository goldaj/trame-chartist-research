"""H1-882: a majority cycle among three clauses, with causal prefix."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="5e08e8a128f198154df6ec6f1c5a53b6f516cfcc"
def vote(a,b,c):
    pair=np.stack((a-b,b-c,c-a),axis=1)
    signs=np.where(abs(pair)>1e-12,np.sign(pair),0.)
    has=(signs!=0).all((1,2))
    majority=np.sign(signs.sum(2))
    cyc=(majority==majority[:,0,None]).all(1)&has
    same=lambda x,y:(x==y).all(1)
    col=signs.transpose(0,2,1)
    distinct=~(same(col[:,0],col[:,1])|same(col[:,0],col[:,2])|same(col[:,1],col[:,2]))
    return cyc,has&distinct&~cyc,majority[:,0]


def check():
    a=np.array([[3,1,2.]]);b=np.array([[2,3,1.]]);c=np.array([[1,2,3.]])
    assert vote(a,b,c)[0][0]
    a[0,2]=3;b[0,2]=2;c[0,2]=1
    assert not vote(a,b,c)[0][0]
    a[0,2]=3;b[0,2]=1;c[0,2]=2
    assert vote(a,b,c)[1][0]


def glyph(features,active,ret,step,mode):
    n,w,_=features.shape
    d=10//step
    counts=active.cumsum(1)
    cum=features.cumsum(1)
    numA=counts[:,d-1];numB=counts[:,2*d-1]-numA
    a=cum[:,d-1]/np.maximum(1,numA[:,None])
    b=(cum[:,2*d-1]-cum[:,d-1])/np.maximum(1,numB[:,None])
    p=ret.cumsum(1)
    out=np.zeros((n,6))
    for j in range(2*d,w):
        nc=counts[:,j]-counts[:,2*d-1]
        cc=(cum[:,j]-cum[:,2*d-1])/np.maximum(1,nc[:,None])
        z=cc[:,[0,2,1]] if mode=="swap" else cc
        cyc,alt,orient=vote(a,b,z)
        hit=(alt if mode=="distinct" else cyc)&(out[:,0]==0)&(numA>=2)&(numB>=2)&(nc>=2)
        out[hit]=np.c_[np.ones(n),np.full(n,(j+1)*step/30),
           orient if mode!="distinct" else np.zeros(n), np.sign(p[:,j]-p[:,2*d-1]),
           cc[:,0]/np.maximum(cc.sum(1),1e-14), (cc[:,1]-cc[:,2])/np.maximum(cc[:,1:].sum(1),1e-14)][hit]
    return out


def fields(x,step):
    x=x.reshape(-1,30//step,step,5)
    o=x[:,:,0,0];c=x[:,:,-1,3]
    h=x[...,1].max(2);l=x[...,2].min(2)
    a=x[...,4].sum(2)>0
    f=np.stack((abs(c-o),h-np.maximum(o,c),np.minimum(o,c)-l),axis=2)/o[...,None]
    return f*a[...,None],a,(np.log(c)-np.log(o))*a


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,6)) for k in ("full","coarse","distinct","swap")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)&np.isfinite(z).all((1,2))
        u=fields(z,1);v=fields(z,5)
        for k,r,st,mode in (("full",u,1,"full"),("distinct",u,1,"distinct"),("swap",u,1,"swap"),("coarse",v,5,"full")):
            mat[k][s]=glyph(*r,st,mode)
    return mat,ok


def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-3*tr.H1
    mat,complete=make(mt,mx,end)
    ok=oo&complete
    embargo=stamp("2017-01-01")-20*tr.H1
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&ok
    rich=(ts<embargo)&ok
    adj=ok[ii];pp={"base":q.copy()};counts={}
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
        desc[name]=dict(closed=int(hit.sum()),median_min=float(np.median(v[hit,1])*30) if hit.any() else None,
                        median_body_share=float(np.median(v[hit,4])) if hit.any() else None,
                        train_closed_short=int((short&(qx[:,0]>0)).sum()),
                        train_closed_long=int((rich&(qx[:,0]>0)).sum()))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
