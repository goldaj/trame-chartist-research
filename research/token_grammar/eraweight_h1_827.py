"""H1-827: downweight older closed clauses by liquidity and amplitude."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="7ebc23695f2eee37b15932586511b93736915697"
from research.token_grammar.gapreturn_h1_826 import pack,check
def wfit(x,y,w,ev):
    use=w>0; ww=w[use]; a=x[use]; b=y[use]
    mu=np.average(a,weights=ww,axis=0)
    sd=np.maximum(1.,np.sqrt(np.average((a-mu)**2,weights=ww,axis=0)))
    u=(a-mu)/sd; v=(x[ev]-mu)/sd
    f=np.linalg.solve((u.T*ww)@u/ww.sum()+.1*np.eye(u.shape[1]),
                      (u.T*ww)@(b-np.average(b,weights=ww))/ww.sum())
    return v@f


def transport(f,old,recent):
    bounds=[np.unique(np.quantile(f[recent,i],[1/3,2/3])) for i in range(f.shape[1])]
    code=np.zeros(len(f),int); m=1
    for i,b in enumerate(bounds):
        size=len(b)+1
        code+=m*np.searchsorted(b,f[:,i],side="right")
        m*=size
    a=np.bincount(code[old],minlength=m); b=np.bincount(code[recent],minlength=m)
    ratio=np.minimum(1,((b+1)/(b.sum()+m))/((a+1)/(a.sum()+m)))
    return np.where(old,ratio[code],recent.astype(float)),dict(
      bounds=[v.tolist() for v in bounds],old_counts=a.tolist(),recent_counts=b.tolist(),ratios=ratio.tolist())


def make(t,x,end):
    n=len(end); mat=np.zeros((n,5));features=np.zeros((n,2));ok=np.zeros(n,bool)
    for a in range(0,n,1600):
        s=slice(a,a+1600)
        times=end[s,None]-60*np.arange(30,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]; raw=z[:,1:,4]
        ok[s]=(t[ix]==times).all(1)&(raw>0).any(1)
        logs=np.log(z[:,1:,3])
        p=np.clip(np.rint((logs-np.log(z[:,[0],3]))/.0005),-32,32).astype(int)
        mat[s]=pack(p,1)
        features[s]=np.c_[(raw>0).mean(1),np.ptp(logs,axis=1)]
    return mat,features,ok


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
    x,f,complete=make(mt,mx,end)
    ok=oo&complete
    closed=x[:,0]>0
    embargo=stamp("2017-01-01")-20*tr.H1
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&ok&closed
    rich=(ts<embargo)&ok&closed
    old_only=rich&~short
    adj=ok[ii];c=closed[ii]&adj;pp={"base":q.copy()};counts={}
    assert (short.sum(),rich.sum())==(14453,29461)
    joint, counts["joint"] = transport(f[:,[0,1]],old_only,short)
    amp, counts["amplitude"] = transport(f[:,[1]],old_only,short)
    uniform=np.where(old_only,joint[old_only].mean(),short.astype(float))
    np.testing.assert_allclose(uniform[old_only].sum(),joint[old_only].sum())
    for name,w in dict(recent=short.astype(float),full=rich.astype(float),amplitude=amp,uniform=uniform,cross=joint).items():
        pp[name]=q.copy();pp[name][c]=np.clip(q[c]+.5*wfit(x,yy,w,ii[c]),0,1)
        assert np.array_equal(pp[name][~c],q[~c])
        counts.setdefault(name,{}).update(old_mass=float(w[old_only].sum()),weight_sum=float(w.sum()),
                                           effective_n=float(w.sum()**2/(w@w)))
    np.testing.assert_allclose(wfit(x,yy,rich.astype(float),ii[c]),fit(x,yy,rich,ii[c]),atol=2e-15)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),closed_monitor=int(c.sum()),weights=counts,
      closed=summary(t[c],y[c],p[c],{k:v[c] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
