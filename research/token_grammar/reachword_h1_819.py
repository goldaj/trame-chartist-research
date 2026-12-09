"""H1-819: first observed strongly connected token graph."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="f2f6124f1b06335b499c8e123b9a6ebe26cd44a1"
def pack(symbol, minute, seen_only=False):
    n,w=symbol.shape
    out=np.zeros((n,5))
    active=np.arange(n)
    bit=(1<<np.arange(4)).astype(np.uint8)
    reach=np.tile(bit,(n,1)); edges=np.zeros((n,4),np.uint8)
    last=np.full(n,-1); seen=np.zeros(n,np.uint8)
    high=np.zeros(n,int); obs=np.zeros(n,int)
    cardinal=np.array([v.bit_count() for v in range(16)])
    for k in range(w):
        s=symbol[active,k]; take=s>=0
        r,s=active[take],s[take]
        seen[r]|=bit[s]; high[r]+=(s%2); obs[r]+=1
        e=(last[r]>=0)&(last[r]!=s)
        rr,u,v=r[e],last[r[e]],s[e]
        edges[rr,u]|=bit[v]
        can=(reach[rr]&bit[u,None])!=0
        reach[rr]|=np.where(can,reach[rr,v,None],0).astype(np.uint8)
        last[r]=s
        hit=(seen[r]==15) if seen_only else (reach[r]==15).all(1)
        close=r[hit]
        out[close]=np.c_[np.ones(len(close)),np.full(len(close),(k+1)*minute/60),
                        cardinal[edges[close]].sum(1)/12,np.where(last[close]>=2,1,-1),
                        high[close]/obs[close]]
        active=active[out[active,0]==0]
        if len(active)==0:break
    return out


def check():
    a=np.array([[0,1,2,3,1,0],[0,1,2,3,1,3]])
    strong=pack(a,1)
    assert strong[:,0].tolist()==[1,0] and strong[0,1]==6/60
    assert (pack(a,1,True)[:,1]==4/60).all()
    np.testing.assert_array_equal(strong[0],pack(np.c_[a,[3,0]],1)[0])


def make(t,x,end):
    n=len(end)
    mats={k:np.zeros((n,5)) for k in ("full","coarse","seen","lagged")}
    ok=np.zeros(n,bool)
    for a in range(0,n,1600):
        s=slice(a,a+1600)
        times=end[s,None]-60*np.arange(119,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]; raw=z[:,:,4]
        ok[s]=(t[ix]==times).all(1)&(raw[:,:60]>0).any(1)&(raw[:,60:]>0).any(1)
        for step in (1,5):
            brakes=60//step
            v=raw.reshape(-1,2*brakes,step).sum(2)
            bounds=np.median(v[:,:brakes],axis=1)[:,None]
            body=z[:,step-1::step,3]-z[:,::step,0];body=body[:,brakes:]
            sign=lambda vv:np.where(body==0,-1,2*(body>0)+(vv>bounds))
            symbol=sign(v[:,brakes:])
            if step==1:
                mats["full"][s]=pack(symbol,1)
                mats["seen"][s]=pack(symbol,1,True)
                mats["lagged"][s]=pack(sign(v[:,brakes-1:-1]),1)
            else:
                mats["coarse"][s]=pack(symbol,5)
    return mats,ok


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
            pp[k]=q.copy();pp[k][adj]=np.clip(q[adj]+.5*fit(qx,yy,train,ii[adj]),0,1)
    pp["cross"]=pp.pop("full_long")
    desc={}
    for name,qx in mat.items():
        v=qx[ii[adj]]; hit=v[:,0]>0
        desc[name]=dict(closed=int(hit.sum()),median_min=float(np.median(v[hit,1])*60),
                        median_density=float(np.median(v[hit,2])))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
