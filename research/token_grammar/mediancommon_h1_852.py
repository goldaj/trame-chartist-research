"""H1-852: MEDIANBRAID at support and observation opportunities aligned."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="f557cac4bf92c2bd72c6d4bb1149ba8890b843f5"
def glyph(p,nom,wm,clock,instant=False):
    a=np.sign(wm-nom)
    lo=np.minimum(wm,nom);hi=np.maximum(wm,nom)
    valid=(p>lo)&(p<hi)
    n,w=p.shape
    first=np.zeros(n);out=np.zeros((n,5))
    for j in range(w):
        stage=valid[:,j]&(out[:,0]==0)
        close=stage if instant else stage&(a[:,j]*first<0)
        gap=hi[:,j]-lo[:,j]
        where=np.divide(p[:,j]-lo[:,j],gap,out=np.zeros(n),where=gap>0)
        out[close]=np.c_[np.ones(n),np.full(n,clock[j]/30),a[:,j],gap/np.maximum(np.abs(lo[:,j]),1e-14),where][close]
        use=stage&(first==0)
        first[use]=a[use,j]
    return out


def check():
    p=np.array([[1.5,1.5,1.5]])
    n=np.array([[1.,2.,1.]])
    m=np.array([[2.,1.,2.]])
    x=glyph(p,n,m,[1,2,3])
    assert x[0,1]==2/30 and x[0,2]==-1
    assert not glyph(p[:,:1],n[:,:1],m[:,:1],[1])[0,0]
    np.testing.assert_array_equal(x,glyph(p[:,:2],n[:,:2],m[:,:2],[1,2]))
    assert not glyph(p[:,[0,2]],n[:,[0,2]],m[:,[0,2]],[1,3])[0,0]


def centers(px,vol,w):
    from numpy.lib.stride_tricks import sliding_window_view as sw
    a=sw(px,w,axis=1)[:,:-1]
    b=sw(vol,w,axis=1)[:,:-1]
    i=np.argsort(a,axis=2,kind="stable")
    z=np.take_along_axis(a,i,axis=2)
    cum=np.cumsum(np.take_along_axis(b,i,axis=2),axis=2)
    tot=cum[:,:,-1]
    k=(cum>=.5*tot[:,:,None]).argmax(2)
    med=(z[:,:,(w-1)//2]+z[:,:,w//2])/2
    weighted=np.take_along_axis(z,k[:,:,None],axis=2)[:,:,0]
    weighted[tot<=0]=np.nan
    return px[:,w:],med,weighted


def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,5)) for k in ("full","clock","coarse","instant")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(64,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]; raw=z[:,:,4]; price=z[:,:,3]
        ok[s]=(t[ix]==times).all(1)&(raw>=0).all(1)&(price>0).all(1)
        # 65 raw minutes: last 60 have 30 history + 30 event bars.
        minute=centers(price[:,-60:],raw[:,-60:],30)
        clock=tuple(v[:,4::5] for v in minute)
        coarse=centers(price[:,-60:].reshape(-1,12,5)[:,:,-1],raw[:,-60:].reshape(-1,12,5).sum(2),6)
        for key,z,axis in (("full",minute,np.arange(1,31)),("clock",clock,np.arange(5,31,5)),("coarse",coarse,np.arange(5,31,5)),("instant",minute,np.arange(1,31))):
            mat[key][s]=glyph(*z,axis,key=="instant")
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
            if c.any() and (train&closed).any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,train&closed,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    desc={}
    for name,qx in mat.items():
        v=qx[ii[adj]]; hit=v[:,0]>0
        desc[name]=dict(closed=int(hit.sum()),median_min=float(np.median(v[hit,1])*30) if hit.any() else None,
                        median_corridor_width=float(np.median(v[hit,3])) if hit.any() else None,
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
