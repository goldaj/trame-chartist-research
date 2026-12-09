"""H1-907: first global parity contradiction created by a fresh pair."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="422e3afedc1fc20fc5052f52e5b97e0203f413da"
def assignments():
    t=np.zeros((3,3,2),np.uint32)
    for k in range(32):
        bits=[1]+[(k>>j)&1 for j in range(5)]
        for i in range(3):
            for j in range(3):
                t[i,j,int(bits[i]==bits[3+j])]|=np.uint32(1<<k)
    return t


MAP=assignments()
POP=np.array([j.bit_count() for j in range(65536)],np.uint8)


def glyph(edges,step,mode):
    u,v,d,active=edges
    n,m=u.shape
    support=np.full(n,0xffffffff,np.uint32)
    seen=np.zeros(n,np.uint16)
    out=np.zeros((n,7))
    ne=np.zeros(n,int)
    for j in range(m):
        a,b=u[:,j],v[:,j]
        used=active[:,j]
        edge=(1<<(3*a+b)).astype(np.uint16)
        fresh=used&((seen&edge)==0)
        ne+=fresh
        parity=np.ones(n,int) if mode=="cycle" else (d[:,j]>0).astype(int)
        x=np.where(used,support&MAP[a,b,parity],support)
        if mode=="cycle":
            hit=fresh&(x==support)
        else:
            hit=used&(x==0)&(support!=0)
            if mode=="full":hit&=fresh
        hit&=out[:,0]==0
        y=support[hit]
        out[hit]=np.c_[np.ones(hit.sum()),np.full(hit.sum(),(j+1)*step/30),
            a[hit]-1,b[hit]-1,d[hit,j],ne[hit]/9,(POP[y&65535]+POP[y>>16])/32]
        seen|=np.where(used,edge,0).astype(np.uint16)
        support=x
    return out


def check():
    a=np.array([[0,0,1,1]]);b=np.array([[0,1,0,1]])
    x=np.array([[1.,1.,1.,-1.]])
    z=glyph((a,b,x,x!=0),1,"full")
    assert z[0,1]==4/30 and z[0,-1]==4/32
    assert glyph((a,b,abs(x),x!=0),1,"cycle")[0,1]==4/30
    assert not glyph((a,b,abs(x),x!=0),1,"full").any()
    assert glyph((a,a,x,x!=0),1,"any")[0,1]==4/30
    assert not glyph((a,a,x,x!=0),1,"full").any()
    expand=lambda x:np.c_[x,x[:,0]]
    np.testing.assert_array_equal(z,glyph(tuple(map(expand,(a,b,x,x!=0))),1,"full"))
    for i in range(3):
        for j in range(3):
            assert (int(MAP[i,j,0])&int(MAP[i,j,1]))==0 and int(MAP[i,j,0]|MAP[i,j,1])==0xffffffff


def fields(x,step):
    q=x.reshape(x.shape[0],x.shape[1]//step,step,5)
    o=q[:,:,0,0];c=q[:,:,-1,3]
    h=q[:,:,:,1].max(2);l=q[:,:,:,2].min(2);v=q[:,:,:,4].sum(2)
    d=h-l
    b=np.divide(c-o,d,out=np.zeros_like(d),where=d>0)
    w=np.divide(np.minimum(o,c)-l-(h-np.maximum(o,c)),d,out=np.zeros_like(d),where=d>0)
    pv=np.c_[np.zeros(len(q)),v[:,:-1]]
    dv=np.divide(v-pv,v+pv,out=np.zeros_like(v),where=v+pv>0)
    sym=lambda r:1+(r>.25).astype(int)-(r<-.25).astype(int)
    return sym(b),sym(w),dv,(v>0)&(pv>0)&(d>0)&(dv!=0)


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,7)) for k in ("full","coarse","any","cycle")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)
        u=fields(z,1)
        for k in ("full","any","cycle"):mat[k][s]=glyph(u,1,k)
        mat["coarse"][s]=glyph(fields(z,5),5,"full")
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
        desc[name]=dict(closed=int(hit.sum()),median_min=float(np.median(v[hit,1])*30) if hit.any() else None,
                        median_fit_assignments=float(32*np.median(v[hit,6])) if hit.any() else None,
                        train_closed_short=int((short&(qx[:,0]>0)).sum()),
                        train_closed_long=int((rich&(qx[:,0]>0)).sum()))
    primary=adj&(mat["full"][ii,0]>0)
    overlap=primary&(mat["coarse"][ii,0]>0)
    sub=lambda keep: summary(t[keep],y[keep],p[keep],{k:v[keep] for k,v in pp.items()}) if keep.sum()>=40 and np.unique(y[keep]).size==2 else None
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,
      shared_closed=sub(overlap),n_shared=int(overlap.sum()),primary_closed=sub(primary),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
