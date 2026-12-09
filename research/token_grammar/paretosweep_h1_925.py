"""H1-925: two distinct prior Pareto maxima pruned without either axis record."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.halfplaneseal_h1_915 import fields

PROTOCOL="c2ad1ce314b5228e9139f9120687c2bd92e52d68"

def frontier(x,step):
    v=np.round(abs(x),12);b,w=v.transpose(2,0,1)
    n,m,c=v.shape
    active=np.zeros((n,m),bool);distinct=active.copy()
    fp=np.zeros((n,m),int);allp=fp.copy();before=fp.copy()
    modes={k:np.zeros((n,11)) for k in ("full","any","bulk")}
    for j in range(m):
        u,h=b[:,j,None],w[:,j,None]
        a,z=b[:,:j],w[:,:j]
        e=(a==u)&(z==h)
        dominated=(a<=u)&(z<=h)&((a<u)|(z<h))
        is_dominated=(a>=u)&(z>=h)&((a>u)|(z>h))
        k=active[:,:j]
        pruned=(k&dominated).sum(1)
        breadth=(distinct[:,:j]&dominated).sum(1)
        m1,m2=[vx[:,:j].max(1) if j else np.zeros(n) for vx in (b,w)]
        below=(b[:,j]<m1)&(w[:,j]<m2)
        c0=k.sum(1)
        fp[:,j]=pruned;allp[:,j]=breadth
        before[:,j]=c0
        for mode,stop in (("full",below&(pruned>=2)),("any",pruned>=2),("bulk",below&(breadth>=2))):
            take=stop&(modes[mode][:,0]==0)
            if take.any():
                feat=np.c_[np.ones(n),np.full(n,(j+1)*step/30),pruned,breadth,b[:,j],w[:,j],
                           np.sign(x[:,j]),m1-b[:,j],m2-w[:,j],pruned/np.maximum(c0,1)]
                modes[mode][take]=feat[take]
        k&=~dominated
        distinct[:,j]=~e.any(1)
        active[:,j]=distinct[:,j]&~is_dominated.any(1)
    return modes,fp,allp,before

def check():
    x=np.array([[[.8,.01],[.01,.8],[.30,.45],[.45,.30],[.48,.48]]])
    a,_,_,_=frontier(x,1)
    assert a["full"][0,1]==5/30 and a["full"][0,2]==2 and a["full"][0,10]==.5
    assert not frontier(x[:,:4],1)[0]["full"].any()
    np.testing.assert_array_equal(a["full"],frontier(np.concatenate([x,x[:,:1]],1),1)[0]["full"])
    rng=np.random.default_rng(20261209)
    y=rng.integers(0,7,(80,8,2))
    _,fp,bp,bef=frontier(y,1)
    for i,z in enumerate(y):
        for j,q in enumerate(z):
            v={tuple(a) for a in z[:j]}; a,b=q
            p={p for p in v if not any(x>=p[0] and y>=p[1] and (x,y)!=p for x,y in v)}
            assert bef[i,j]==len(p)
            assert fp[i,j]==sum(x<=a and y<=b and (x,y)!=(a,b) for x,y in p)
            assert bp[i,j]==sum(x<=a and y<=b and (x,y)!=(a,b) for x,y in v)

def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,11)) for k in ("full","coarse","any","bulk")}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)&np.isfinite(z).all((1,2))
        u=frontier(fields(z,1),1)[0]
        u["coarse"]=frontier(fields(z,5),5)[0]["full"]
        for k,r in u.items():mat[k][s]=r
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
                        median_removed_count=float(np.median(v[hit,2])) if hit.any() else None,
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
